"""
What are MSP, MAVLink and CoT talking about? Nobody tells it. It only gets what each field does, and never a name.

    python universe.py            grows the things and the objects, and writes universe.md (3 minutes, and then 1: it keeps universe.pt)

1. Two fields are near when two models that never met find them near, alone and inside their message.
2. An angle is not a length: another kind of thing is never the same thing.
3. Two fields seen together in one message are two (1.7 of the sheet). So latitude and longitude can never become one.
4. The nearest ones grow together into things.
5. Things that come together again in another protocol are an object.
"""
import re
import sys
from collections import Counter
from itertools import combinations
from math import log
from random import Random
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from encoder import CARD, HERE, points

import torch
from sentence_transformers import SentenceTransformer
from torch.nn.functional import normalize

from cauldron import cot
from fields import SKIP, mavlink, msp

STOP = 1.5      # how near two heaps have to be to grow together. 0 is as near as any two fields are
CROWD = 10      # near to everything is near to nothing: what a field's 10 nearest have is taken off
ENOUGH = 3      # an object has at least this many things
ALIKE = 0.34    # two bunches that share this much are the same object
KINDS = {       # what kind of thing it is, from its unit, or else from the words
    "turning": (r"^(m?rad|c?deg|ddeg|(deci-)?degrees)/s$", r"[Dd]egrees per second"),
    "speed": (r"^[cdk]?m/(s|h)(\*5)?$", r"meters per second"),
    "force": (r"^(c?mG|m?G|m/s/s)$", None),
    "angle": (r"^(1e-7 )?[cd]?deg(E[57]|/2)?( ?\* ?1e?[07]+)?$|^rad$|^(deci-|centi-)?degrees$", r"\bin degrees\b|\bdegrees\)|Latitude|Longitude|true north"),
    "length": (r"^[cmdk]?m(E4)?$", r"\bmeters\b"),
    "time": (r"^([umdcn]?s|min|Seconds)$", r"[Tt]ime ?stamp|Time this|(starting|ending) time"),
    "voltage": (r"^[mcd]?V$", None),
    "current": (r"^[mcd]?A$", None),
    "charge": (r"^[mc]?Ah|^hJ$|^mWh", r"mAh"),
    "part of 100": (r"^[dc]?%$", None),
    "heat": (r"^c?degC$", None),
    "rhythm": (r"^[MkG]?Hz$", r"\bMHz\b"),
    "pressure": (r"^(h?Pa|mbar)$", None),
    "bytes": (r"^(bytes|[KM]iB)$", r"\(bytes\)"),
    "pixels": (r"^d?pix$", r"\(in pixels\)"),
    "pulse": (r"^PWM$", None),
    "words": (None, r"e-mail|Phone number|host name|\bURL\b|call sign"),
}


def kind(field):
    if field.unit == "us" and re.search(r"RC channel|[Ss]ervo|PWM", field.does):
        return "pulse"
    for name, (unit, words) in KINDS.items():
        if field.unit and unit and re.search(unit, field.unit) or not field.unit and words and re.search(words, field.does):
            return name


class Everything:
    def __init__(self, protocols):
        self.fields, self.where = [], []
        for name, messages in protocols.items():
            seen = set()
            for m in messages:
                for f in m.fields:
                    if len(f.does) > 5 and f.name not in SKIP and (m.name, f.name) not in seen:  # asked and answered is still one field
                        seen.add((m.name, f.name))
                        self.fields.append((f, m.does))
                        self.where.append((name, m.name))
        self.protocol = [p for p, _ in self.where]
        self.kind = [kind(f) for f, _ in self.fields]

    def near(self):
        alone = [f.does for f, _ in self.fields]
        inside = [f"{about[:220]} In it: {f.does}"[:600] for f, about in self.fields]
        texts = list(dict.fromkeys(alone + inside))
        at = {t: i for i, t in enumerate(texts)}
        mpnet = SentenceTransformer("sentence-transformers/all-mpnet-base-v2", device=CARD)
        heads = points(texts).float(), mpnet.encode(texts, convert_to_tensor=True, normalize_embeddings=True).float()
        rows = {p: torch.tensor([i for i, q in enumerate(self.protocol) if q == p], device=CARD) for p in dict.fromkeys(self.protocol)}
        total = torch.zeros(len(alone), len(alone), device=CARD)
        for text in alone, inside:
            for head in heads:
                x = head[[at[t] for t in text]]
                for mine in rows.values():
                    x[mine] = normalize(x[mine] - x[mine].mean(0))  # how a protocol always talks is not what it means
                for a in rows.values():
                    for b in rows.values():
                        s = x[a] @ x[b].T
                        s = 2 * s - s.topk(min(CROWD, len(b)), 1).values.mean(1, keepdim=True) - s.topk(min(CROWD, len(a)), 0).values.mean(0, keepdim=True)
                        total[a[:, None], b[None]] += (s - s.mean()) / s.std() / 4
        kinds = torch.tensor([list(KINDS).index(k) if k else -1 for k in self.kind], device=CARD)
        total[(kinds[:, None] != kinds) & (kinds[:, None] >= 0) & (kinds >= 0)] = -float("inf")
        message = torch.tensor([list(dict.fromkeys(self.where)).index(w) for w in self.where], device=CARD)
        total[message[:, None] == message] = -float("inf")  # observed together, they are two
        return (total + total.T) / 2


def grow(near):
    """The two nearest heaps become one, until none are near enough. A no for one of a heap is a no for the whole heap."""
    near = near.clone()
    size = torch.ones(len(near), device=CARD)
    heaps = [[i] for i in range(len(near))]
    while True:
        best, which = near.max(1)
        i = best.argmax().item()
        j = which[i].item()
        if best[i] < STOP:
            return [h for h in heaps if h]
        together = (near[i] * size[i] + near[j] * size[j]) / (size[i] + size[j])
        together[i] = -float("inf")
        near[i] = near[:, i] = together
        near[j] = near[:, j] = -float("inf")
        size[i] += size[j]
        heaps[i] += heaps[j]
        heaps[j] = []


def bunches(messages):
    """The things that two messages of different protocols have in common, the most surprising first."""
    often = Counter(t for things in messages.values() for t in things)
    found = {}
    for a, b in combinations(messages, 2):
        both = frozenset(messages[a] & messages[b])
        if a[0] != b[0] and len(both) >= ENOUGH:
            found.setdefault(both, set()).update((a, b))
    return sorted(found.items(), key=lambda f: -sum(log(len(messages) / often[t]) for t in f[0]))


def objects(messages):
    """The most surprising bunch is the core of an object. Another one that is mostly in there is the same object, seen from another side.
    The core does not grow with it: position is in everything, and would swallow the rest."""
    kept = []
    for things, who in bunches(messages):
        for core, seen in kept:
            if len(things & core) / len(things) > 1 - ALIKE or len(things & core) / len(things | core) > ALIKE:
                seen |= who
                break
        else:
            kept.append((things, set(who)))
    return kept


if __name__ == "__main__":
    all_ = Everything({"CoT": cot(), "MSP": msp(), "MAVLink": mavlink()})
    if not (HERE / "protocols/universe.pt").exists():
        torch.save(all_.near(), HERE / "protocols/universe.pt")
    things = grow(torch.load(HERE / "protocols/universe.pt", map_location=CARD))
    thing_of = {i: t for t, heap in enumerate(things) for i in heap}
    messages = {}
    for i, where in enumerate(all_.where):
        messages.setdefault(where, set()).add(thing_of[i])

    # would this come out of anything? The same messages, but which thing is which is mixed up for one protocol
    def mixed(seed):
        order = list(range(len(things)))
        Random(seed).shuffle(order)
        return {w: {order[t] for t in m} if w[0] != "MAVLink" else m for w, m in messages.items()}
    real = [len(b) for b, _ in bunches(messages)]
    luck = [[len(b) for b, _ in bunches(mixed(s))] for s in range(5)]
    for least in 3, 4, 5, 6:
        print(f"bunches of {least} or more: {sum(n >= least for n in real)}. Mixed up: {sum(n >= least for one in luck for n in one) / len(luck):.1f}")

    def said(heap):
        parts = []
        for p in dict.fromkeys(all_.protocol):
            names = Counter(all_.fields[i][0].name for i in heap if all_.protocol[i] == p)
            parts.append(", ".join(n for n, _ in names.most_common(3)))
        return parts
    shared = [h for h in things if len({all_.protocol[i] for i in h}) == 3]
    found = objects(messages)
    out = ["# What MSP, MAVLink and CoT are talking about", "", "It only got what each field does. The names are written next to it afterwards, and **nobody has checked it**.", "", f"{len(all_.fields)} fields became {len(things)} things. {len(shared)} things are in all three.", "", "## Objects", "", "Things that come together again in another protocol. An object has no name, only a number.", ""]
    for n, (inside, who) in enumerate(found, 1):
        out += [f"### {n}", "", "Seen in " + ", ".join(f"{m} ({p})" for p, m in sorted(who)[:8]) + (f", and {len(who) - 8} more" if len(who) > 8 else ""), "", "| CoT | MSP | MAVLink |", "|---|---|---|"]
        out += ["| " + " | ".join(said(things[t])) + " |" for t in sorted(inside, key=lambda t: -len(things[t]))] + [""]
    out += ["## Things in all three", "", "| CoT | MSP | MAVLink |", "|---|---|---|"] + ["| " + " | ".join(said(h)) + " |" for h in sorted(shared, key=len, reverse=True)]
    (HERE / "protocols/universe.md").write_text("\n".join(out) + "\n")
    print(f"{len(all_.fields)=} {len(things)=} {len(shared)=} {len(found)=}")
