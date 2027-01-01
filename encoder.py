"""
Fishtrap, a sparse semantic encoder. A text goes in, and a few boxes without names come out.

    python encoder.py make sentences/sentences.tsv        it learns its boxes from many texts, about 1 minute, and keeps them in boxes.pt
    python encoder.py "The floor was soaked with water."  the boxes of a text

A reader puts the text on a map (points), and the cutter cuts that place into boxes (Boxes). What keeps coming back in many texts gets a box.
"""
import ast
import re
import sqlite3
import sys
from collections import Counter
from hashlib import sha256
from pathlib import Path

import torch
from torch.nn.functional import normalize
from transformers import AutoModel, AutoTokenizer

HERE = Path(__file__).parent
READER = Path.home() / "AI/MODELS/hf/Qwen3-Embedding-0.6B"
DRAWER = HERE / "data/points.db"   # everything that was ever read
HEARS = 2047       # pieces of words. What comes after is not heard
AT_A_TIME = 8192   # pieces on the card at once
BOXES = 2048     # how many boxes there are
KEPT = 8         # how many a sentence may use. None: no limit
NESTED = ()      # for example (32, 256, 2048): the first 32 boxes must also do it alone, and so must the first 256. So the broad ones come first
PRICE = 0        # what a box costs, for how much it is used. With no limit, this makes it think before it takes one more
ROUNDS = 4000
AT_ONCE = 1024   # sentences in each round
UNUSED = 200     # rounds without a sentence, and the box is moved
CARD = "cuda:0"

def points(texts):
    """1. A text becomes a point: 1,024 numbers. Texts that mean about the same are close together. What was read before comes out of data/points.db."""
    texts = list(texts)
    DRAWER.parent.mkdir(exist_ok=True)
    drawer = sqlite3.connect(DRAWER)
    drawer.execute("CREATE TABLE IF NOT EXISTS points (text BLOB PRIMARY KEY, point BLOB) WITHOUT ROWID")
    names = [sha256(("\0" + t).encode("utf-8", "surrogatepass")).digest()[:16] for t in texts]
    known = {}
    for i in range(0, len(names), 500):
        some = names[i:i + 500]
        known.update(drawer.execute(f"SELECT text, point FROM points WHERE text IN ({','.join('?' * len(some))})", some))
    new = {n: t for n, t in zip(names, texts) if n not in known}
    if new:
        fresh = [p.tobytes() for p in read(list(new.values())).half().cpu().numpy()]
        drawer.executemany("INSERT OR IGNORE INTO points VALUES (?, ?)", zip(new, fresh))
        drawer.commit()
        known.update(zip(new, fresh))
    drawer.close()
    return normalize(torch.frombuffer(bytearray(b"".join(known[n] for n in names)), dtype=torch.float16).reshape(len(texts), -1).to(CARD).float())


@torch.inference_mode()
def read(texts):
    """The reader itself. Texts of about the same length go together, so that the card never waits and never reads empty places."""
    cut = AutoTokenizer.from_pretrained(READER)
    reader = AutoModel.from_pretrained(READER, dtype=torch.float16).to(CARD).eval()
    pieces = [p[:HEARS] + [cut.pad_token_id] for p in cut(texts, split_special_tokens=True, add_special_tokens=False).input_ids]
    order = sorted(range(len(pieces)), key=lambda i: len(pieces[i]))
    out = torch.empty(len(pieces), reader.config.hidden_size, device=CARD)
    while order:
        longest = len(pieces[order[-1]])
        some, order = order[-max(1, AT_A_TIME // longest):], order[:-max(1, AT_A_TIME // longest)]
        x = torch.tensor([pieces[i] + [cut.pad_token_id] * (longest - len(pieces[i])) for i in some], device=CARD)
        last = torch.tensor([len(pieces[i]) - 1 for i in some], device=CARD)
        there = torch.arange(longest, device=CARD) <= last[:, None]
        seen = reader(input_ids=x, attention_mask=there.long(), use_cache=False).last_hidden_state
        out[some] = normalize(seen[torch.arange(len(some), device=CARD), last].float())
    return out


class Boxes(torch.nn.Module):
    def __init__(self, x):
        super().__init__()
        # 3. a box is a direction. They start on random sentences
        self.out = torch.nn.Parameter(x[torch.randperm(len(x), device=CARD)[:BOXES]].clone())
        self.into = torch.nn.Parameter(self.out.detach().clone())
        self.bias = torch.nn.Parameter(torch.zeros(BOXES, device=CARD))

    def forward(self, x):
        """4. How much x is in each box, only for the ones that fit best. The rest is nothing."""
        much = torch.relu(x @ self.into.T + self.bias)
        if KEPT is None:
            return much
        best = much.topk(KEPT, 1)
        return torch.zeros_like(much).scatter(1, best.indices, best.values)

    def learn(self, x, same=None):
        """same: pairs of places that are one thing in other words. Then the boxes of the one must be able to build the other."""
        steps, idle = torch.optim.Adam(self.parameters(), 1e-3), torch.zeros(BOXES, device=CARD)
        for round_ in range(ROUNDS):
            some = x[torch.randint(len(x), (AT_ONCE,), device=CARD)]
            much = self(some)
            missing = some - much @ self.out  # 5. built again from its boxes. What is missing?
            loss = missing.square().sum(1).mean() + PRICE * much.sum(1).mean()
            if same is not None:
                one, other = same[torch.randint(len(same), (AT_ONCE,), device=CARD)].unbind(1)
                loss = loss + (one - self(other) @ self.out).square().sum(1).mean() + (other - self(one) @ self.out).square().sum(1).mean()
            for first in NESTED:
                loss = loss + (some - much[:, :first] @ self.out[:first]).square().sum(1).mean()
            steps.zero_grad()
            loss.backward()
            steps.step()  # every box moves a little, so that less is missing
            with torch.no_grad():
                idle = torch.where((much > 0).any(0), 0, idle + 1)
                for box in (idle > UNUSED).nonzero().flatten().tolist():  # 6. nobody uses it: put it on something that is still missing
                    self.out[box] = self.into[box] = normalize(missing[torch.randint(AT_ONCE, ())], dim=0)
                    self.bias[box] = idle[box] = 0
                self.out.copy_(normalize(self.out))
            if round_ % 500 == 0 or round_ == ROUNDS - 1:
                print(f"{round_=} missing={loss.item():.2f}")


def split(x, parts=2, tries=4):
    """Sorts x into heaps, so that each one is as close as it can be to the middle of its own heap."""
    best = None
    for _ in range(tries):
        middle = x[torch.randperm(len(x), device=CARD)[:parts]]
        for _ in range(60):
            heap = (x @ middle.T).argmax(1)
            middle = normalize(torch.stack([x[heap == p].sum(0) for p in range(parts)]))
        fit = (x @ middle.T).max(1).values.sum()
        if best is None or fit > best[0]:
            best = fit, heap, middle
    return best[1:]


FLOORS = {"text": ("document", "section", "paragraph", "sentence", "word"), "code": ("file", "class", "function", "line", "name")}


def chips(path):
    """The chipper. Any file is cut up, from big to small: (floor, the place of the chip that it was cut from, text). The whole file is the first."""
    path = Path(path)
    whole = path.read_text(encoding="utf-8", errors="replace")
    out = [(0, None, whole)]

    def cut(floor, parent, text):
        if len(text.strip()) > 1:
            out.append((floor, parent, text.strip()))
        return len(out) - 1

    if path.suffix == ".py":
        def inside(node, parent):
            for x in node.body:
                if isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant):
                    continue  # a docstring is not code
                if isinstance(x, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                    inside(x, cut(1 if isinstance(x, ast.ClassDef) else 2, parent, bare(x)))
                    continue
                for line in ast.walk(x):
                    if isinstance(line, ast.stmt) and not isinstance(line, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                        at = cut(3, parent, ast.unparse(line).split("\n")[0])
                        for name in dict.fromkeys(n.id if isinstance(n, ast.Name) else n.attr for n in ast.walk(line) if isinstance(n, (ast.Name, ast.Attribute))):
                            cut(4, at, name)
        inside(ast.parse(whole), 0)
        return out
    section = paragraph = 0
    for block in re.split(r"\n\s*\n|\n(?=#+ )|(?<=\n)(?=[-*|] )", whole):
        if block.startswith("#"):
            section = cut(1, 0, block)
        paragraph = cut(2, section, block)
        for sentence in re.split(r"(?<=[.!?:])\s+|\n", block):
            at = cut(3, paragraph, sentence.strip("#|>*- "))
            for word in dict.fromkeys(re.findall(r"[^\W\d_]{3,}", sentence)):
                cut(4, at, word)
    # a section is its title and everything under it
    under = {}
    for floor, parent, text in out:
        if floor == 2 and parent:
            under.setdefault(parent, []).append(text)
    return [(f, p, "\n\n".join(under[i]) if f == 1 and i in under else t) for i, (f, p, t) in enumerate(out)]


def bare(node):
    """The source of a function or a class, without what is explained in words."""
    node = ast.parse(ast.unparse(node)).body[0]
    for x in ast.walk(node):
        if isinstance(x, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and ast.get_docstring(x):
            x.body = x.body[1:] or [ast.Pass()]
    return ast.unparse(node)


def make(texts):
    """It learns from many texts what keeps coming back. The boxes are kept in boxes.pt."""
    torch.manual_seed(0)
    x = points(texts)
    usual = x.mean(0)  # 2. what is always there says nothing
    x = normalize(x - usual)
    boxes = Boxes(x)
    boxes.learn(x)
    torch.save({"boxes": boxes.state_dict(), "usual": usual, "x": x}, HERE / "boxes.pt")


def load():
    kept = torch.load(HERE / "boxes.pt", map_location=CARD)
    x, usual = kept["x"], kept["usual"]
    boxes = Boxes(x)
    boxes.load_state_dict(kept["boxes"])
    return boxes, usual, x


def encode(texts):
    """A text goes in, and its boxes come out: how much of it is in each. Nearly all of them are 0."""
    boxes, usual, _ = load()
    with torch.no_grad():
        return boxes(normalize(points(texts) - usual))


if __name__ == "__main__":
    what, *said = sys.argv[1:]
    if what == "make":
        make([line.split("\t")[-1] for line in Path(said[0]).read_text(encoding="utf-8").split("\n") if line])
    else:
        for text, much in zip(sys.argv[1:], encode(sys.argv[1:])):
            print(text, *(f"{box}:{much[box].item():.2f}" for box in much.argsort(descending=True)[:KEPT].tolist() if much[box] > 0))
