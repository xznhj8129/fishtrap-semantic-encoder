"""
What comes out of the encoder for everyday sentences? A box has no name. It is shown by the sentences that are the most in it.

    python everyday.py minus "sentence" "other sentence"     what both have, what only the one has, what only the other has
    python everyday.py down 1413                             opens a box: split in two, and again. Minus shows the numbers
    python everyday.py up 2                                  only two heaps for everything

sentences.tsv: language, tab, sentence. These are from tatoeba.org (CC BY 2.0). The encoder has learned from them.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from encoder import *

LANGUAGE, TEXT = zip(*(line.split("\t") for line in (HERE / "sentences/sentences.tsv").read_text(encoding="utf-8").split("\n") if line))


def show(rows, x, middle, many=3):
    return [TEXT[i] for i in rows[(x @ middle).argsort(descending=True)[:many]].tolist()]


def down(rows, x, depth=0):
    here = normalize(x[rows] - x[rows].mean(0))  # what they all share is taken off, or they cannot be told apart
    heap, middle = split(here)
    for p in range(2):
        mine = rows[heap == p]
        print("      " * depth + f"[{len(mine)}]", show(mine, here[heap == p], middle[p]))
        if depth < 2 and len(mine) > 3:
            down(mine, x, depth + 1)


def up(x, parts):
    """The languages would be the first difference, and the names of a few people the second. Both are taken off."""
    language = torch.tensor([sorted(set(LANGUAGE)).index(one) for one in LANGUAGE], device=CARD)
    small = Counter(w for t in TEXT for w in re.findall(r"\b[a-zà-ÿ]+", t))
    big = Counter(w for t in TEXT for w in re.findall(r"(?<=[a-zà-ÿ,] )[A-ZÀ-Ý][a-zà-ÿ]+", t))
    names = {w for w, n in big.items() if n > small[w.lower()]}
    rows = torch.tensor([i for i, t in enumerate(TEXT) if not names & set(re.findall(r"[^\W\d_]+", t))], device=CARD)
    x = x[rows]
    for one in language.unique():
        mine = language[rows] == one
        x[mine] -= x[mine].mean(0)
    x = normalize(x)
    heap, middle = split(x, parts)
    print(f"{len(rows)=} {len(names)=}")
    for p in range(parts):
        print(f"[{(heap == p).sum()}]", *show(rows[heap == p], x[heap == p], middle[p], 8), sep="\n    ")


if __name__ == "__main__":
    torch.manual_seed(0)
    what, *said = sys.argv[1:]
    boxes, usual, x = load()
    with torch.no_grad():
        if what == "up":
            up(x, int(said[0]))
            sys.exit()
        inside = torch.cat([boxes(part) for part in x.split(AT_ONCE)])
        if what == "down":
            down(inside[:, int(said[0])].nonzero().flatten(), x)
        if what == "minus":
            mine = boxes(normalize(points(said) - usual))
            one, other = mine > 0
            for title, these in ("both", one & other), (said[0], one & ~other), (said[1], other & ~one):
                print(f"\n{title}")
                for box in sorted(these.nonzero().flatten().tolist(), key=lambda b: -mine[:, b].max()):
                    print(f"  {box:5}", [TEXT[i] for i in inside[:, box].topk(3).indices.tolist()])
