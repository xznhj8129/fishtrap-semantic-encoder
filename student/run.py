"""
A SMALL READER THAT LEARNS FROM THE BIG ONE

What:    The reader of the encoder (Qwen3-Embedding, 440 million weights for each piece of a word) has already read about 160,000 texts. A small
         one (multilingual MiniLM, 21 million) learns to point to the same places on the map. It only ever sees a text and the point.
Why:     The reader takes all the time. It uses the whole graphics card, so no other language makes it faster: it has to be less work.
         A small reader could also run without a graphics card, on a drone or a phone.
Expect:  (Claude, 31 December 2026, before it was run)
         Speed: 15,000 sentences a second on the card, and 1,000 without it. The big one: 900.
         The 120 troubles: 80% in the first three, and 94% for the big one. Without any lesson the small one had 79%, on its own map.
         On sentences that it never met, 60% of the 8 boxes are the same.
Result:  Put aside on 31 December 2026. It was raised on points that still had the letters <|endoftext|> in them.
         Speed: 14,638 on the card, and 443 without it. The 120 troubles: 77%, no better than without any lesson. On sentences that it never
         met, 63% of the boxes are the same. So about one box in three is wrong: good for a quick look, and for nothing that counts.

    python run.py learn      about 40 minutes, and keeps it in student.pt
    python run.py            compares the two
"""
import json
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from encoder import CARD, AutoModel, AutoTokenizer, load, normalize, points, torch

SMALL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
STEPS, AT_ONCE, HEARS = 8000, 256, 128


class Student(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.cut = AutoTokenizer.from_pretrained(SMALL)
        self.reader = AutoModel.from_pretrained(SMALL)
        self.turn = torch.nn.Linear(self.reader.config.hidden_size, 1024)

    def forward(self, texts):
        x = self.cut(texts, padding=True, truncation=True, max_length=HEARS, return_tensors="pt").to(self.turn.weight.device)
        seen = self.reader(**x).last_hidden_state
        there = x["attention_mask"][..., None].to(seen.dtype)
        return normalize(self.turn((seen * there).sum(1) / there.sum(1)).float())

    @torch.inference_mode()
    def read(self, texts):
        order = sorted(range(len(texts)), key=lambda i: len(texts[i]))
        out = torch.empty(len(texts), 1024, device=self.turn.weight.device)
        for i in range(0, len(order), 512):
            out[order[i:i + 512]] = self([texts[j] for j in order[i:i + 512]])
        return out


def lessons():
    """All texts with their points. One in twenty everyday sentences is kept apart."""
    everyday = [line.split("\t")[1] for line in (HERE.parent / "sentences/sentences.tsv").read_text(encoding="utf-8").split("\n") if line]
    random.Random(0).shuffle(everyday)
    kept = torch.load(HERE.parent / "depth/depth.pt")
    rest = {kept["rows"][i][3]: p for i, p in zip(kept["heard"], kept["place"]) if len(kept["rows"][i][3]) < 600}
    return everyday[2000:] + list(rest), torch.cat([points(everyday[2000:]), normalize(kept["x"][list(rest.values())].to(CARD).float())]), everyday[:2000]


if __name__ == "__main__":
    student = Student().to(CARD)
    if sys.argv[1:] == ["learn"]:
        texts, where, _ = lessons()
        print(f"{len(texts)=}")
        steps = torch.optim.AdamW([{"params": student.reader.parameters(), "lr": 1e-4}, {"params": student.turn.parameters(), "lr": 1e-3}], weight_decay=0.01)
        pace = torch.optim.lr_scheduler.OneCycleLR(steps, [1e-4, 1e-3], STEPS, pct_start=0.05)
        for step in range(STEPS):
            some = torch.randint(len(texts), (AT_ONCE,))
            with torch.autocast("cuda", torch.bfloat16):
                near = (student([texts[i] for i in some.tolist()]) * where[some.to(CARD)]).sum(1)
            steps.zero_grad()
            (1 - near).mean().backward()
            torch.nn.utils.clip_grad_norm_(student.parameters(), 1)
            steps.step()
            pace.step()
            if step % 1000 == 0 or step == STEPS - 1:
                print(f"{step=} how near to the big one: {near.mean().item():.3f}", flush=True)
        torch.save(student.half().state_dict(), HERE / "student.pt")
        sys.exit()

    student.load_state_dict(torch.load(HERE / "student.pt", map_location=CARD))
    student.half().eval()
    everyday = lessons()[2]
    big, small = points(everyday), student.read(everyday)
    print(f"sentences that it never met: how near to the big one {(big * small).sum(1).mean():.3f}")
    boxes, usual, _ = load()
    with torch.no_grad():
        a, b = (boxes(normalize(x - usual)) > 0 for x in (big, small))
        print(f"the same boxes: {100 * (a & b).sum() / a.sum():.0f}%")
        kept = json.loads((HERE.parent / "data/enc.json").read_text())  # the 120 troubles of sentences/doors2.py
        n, right = kept["n"], torch.tensor(kept["gd"], device=CARD)
        for name, x in ("big", points(kept["s"])), ("small", student.read(kept["s"])):
            one, other = (normalize(y - x[:n].mean(0)) for y in (x[:n], x[n:n + len(right)]))
            hit = (other @ one.T).topk(3, 1).indices == right[:, None]
            print(f"the 120 troubles, {name}: first {100 * hit[:, 0].float().mean():.0f}%, in the first three {100 * hit.any(1).float().mean():.0f}%")
    many = lessons()[0][:38000]
    student.read(many[:512])
    for where, texts in (CARD, many), ("cpu", many[:3000]):
        student = student.to(where) if where != "cpu" else student.to(where).float()
        start = time.time()
        student.read(texts).sum().item()
        print(f"speed on {where}: {len(texts) / (time.time() - start):,.0f} sentences a second")
