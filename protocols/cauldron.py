"""
Every field of CoT, MAVLink and MSP in one pot. What does each one mean in the other two? Yes, maybe, or nothing like it.
It only gets what a field does. Names and units are written next to it afterwards.

    python cauldron.py cot                    every CoT field, to cot.md
    python cauldron.py msp                    every MSP field, to msp.md. Also: mavlink
    python cauldron.py cot point.hae          one field, and the five closest in each of the others

How it learns to say no: it takes a field whose partner is known by its name, takes that partner out of the room, and looks how close
the best wrong one gets. "Sure 95" means closer than 95 of 100 wrong ones.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from encoder import CARD, HERE, points

import torch
from sentence_transformers import SentenceTransformer
from torch.nn.functional import normalize

from fields import Field, Message, clean, mavlink, msp

COT = HERE.parent / "data/tak_xsd_schema/mitre"
XS = "{http://www.w3.org/2001/XMLSchema}"
YES, NOTHING = 95, 50  # how sure
LONG = 260             # letters. MITRE explains some fields over a whole page, and the first sentences say what it is
GENERIC = {"type", "id", "count", "flags", "status", "index", "value", "mode", "name", "version", "param", "reserved"}  # a name that says nothing
SAME_NAME = {"latitude": "lat", "longitude": "lon", "lng": "lon", "altitude": "alt", "temp": "temperature", "hdg": "heading", "timeusec": "time", "timebootms": "time", "timestamp": "time"}


def cot():
    def inside(part, owner):
        for x in part:
            name = x.get("name")
            if x.tag == XS + "attribute" and name and name != "version":
                does = ""
                for sentence in re.split(r"(?<=[.!?])\s+(?=[A-Z])", clean(" ".join("".join(d.itertext()) for d in x.iterfind(f"{XS}annotation/{XS}documentation")))):
                    if does and len(does) + len(sentence) > LONG:
                        break
                    does = f"{does} {sentence}".strip()
                yield Message(owner, "", [Field(name, does[:400], "")])
            yield from inside(x, name if x.tag == XS + "element" and name else owner)
    for file in sorted(COT.glob("*.xsd")):
        yield from inside(ET.parse(file).getroot(), file.stem)


class Pot:
    """All fields of one protocol, seen by two heads that never met: Qwen3-Embedding and mpnet."""
    def __init__(self, messages, mpnet, kept):
        found = {}
        for m in messages:
            for f in m.fields:
                if len(f.does) > 8:
                    found.setdefault((f"{m.name}.{f.name}", f.does), f)
        self.names = [n for n, _ in found]
        self.fields = list(found.values())
        does = [f.does for f in self.fields]
        new = [d for d in dict.fromkeys(does) if d not in kept]
        if new:
            kept.update(zip(new, points(new).cpu()))
        heads = torch.stack([kept[d] for d in does]).to(CARD), mpnet.encode(does, convert_to_tensor=True, normalize_embeddings=True)
        # how a protocol always talks is taken off: it is not what a field means
        self.heads = [normalize(x.float() - x.float().mean(0)) for x in heads]
        bare = [re.sub(r"[^a-z]", "", f.name.lower()) for f in self.fields]
        self.bare = [SAME_NAME.get(b, b) for b in bare]

    def close(self, other):
        return sum(a @ b.T for a, b in zip(self.heads, other.heads))


def wrong_ones(one, other):
    """The partner is taken out of the room. How close does the best wrong one get?"""
    close = one.close(other)
    best = []
    for i, name in enumerate(one.bare):
        if name in GENERIC or name not in other.bare:
            continue
        partner = torch.tensor([name in b or (len(b) > 2 and b in name) for b in other.bare], device=CARD)
        best.append(close[i].masked_fill(partner, -9).max())
    return torch.stack(best).sort().values


def verdict(sure):
    return "yes" if sure >= YES else "maybe" if sure >= NOTHING else "nothing"


if __name__ == "__main__":
    which, *asked = sys.argv[1:]
    keep = HERE / "protocols/cauldron.pt"
    kept = torch.load(keep) if keep.exists() else {}
    mpnet = SentenceTransformer("sentence-transformers/all-mpnet-base-v2", device=CARD)
    pots = {name: Pot(read(), mpnet, kept) for name, read in {"cot": cot, "mavlink": mavlink, "msp": msp}.items()}
    torch.save(kept, keep)
    wrong = wrong_ones(pots["msp"], pots["mavlink"])
    mine = pots.pop(which)

    rows = [[] for _ in mine.names]
    for name, other in pots.items():
        best = mine.close(other).topk(5, 1)
        for row, near, index in zip(rows, best.values, best.indices.tolist()):
            row.append([(100 * (wrong < s).float().mean().item(), other.names[i], other.fields[i].unit) for s, i in zip(near, index)])

    if asked:
        i = mine.names.index(asked[0])
        print(f"{asked[0]}: {mine.fields[i].does}")
        for name, five in zip(pots, rows[i]):
            print(f"\n{name}: {verdict(five[0][0])}", *(f"{sure:4.0f}  {n} {unit}" for sure, n, unit in five), sep="\n")
        sys.exit()

    out = [f"# {which}: what does it mean in {' and '.join(pots)}?", "", "Made by a machine that never saw the names. **Nobody has checked it.**", "", f"*Sure* is how many of 100 wrong ones are further away. From {YES} it says yes, and below {NOTHING} nothing like it.", ""]
    out += [f"| {which} | " + " | ".join(f"{p} | sure" for p in pots) + " |", "|---|" + "---|---|" * len(pots)]
    order = sorted(range(len(rows)), key=lambda i: -sum(five[0][0] for five in rows[i]))
    for i in order:
        cells = [f"{'' if verdict(five[0][0]) != 'nothing' else 'nothing, not even '}{five[0][1]} {five[0][2]}".strip() + f" | {five[0][0]:.0f}" for five in rows[i]]
        out.append(f"| {mine.names[i]} {mine.fields[i].unit} | " + " | ".join(cells) + " |")
    (HERE / f"protocols/{which}.md").write_text("\n".join(out) + "\n")
    for n, name in enumerate(pots):
        said = [verdict(row[n][0][0]) for row in rows]
        print(f"{which} in {name}: {said.count('yes')} yes, {said.count('maybe')} maybe, {said.count('nothing')} nothing like it")
    alone = [mine.names[i] for i, row in enumerate(rows) if all(verdict(five[0][0]) == "nothing" for five in row)]
    print(f"in none of the others: {len(alone)} of {len(rows)}")
