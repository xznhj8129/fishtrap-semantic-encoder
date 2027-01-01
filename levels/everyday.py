"""
EVERYDAY SENTENCES, WITH 8, 4, 2 AND 1 BOXES

What:    The 40,000 everyday sentences, and the boxes of the encoder that were raised on them. Each sentence is looked at with 8 boxes, then 4, 2 and 1.
         cut       The strongest ones are kept. So the 4 are always inside the 8.
         again     The sentence goes through with 8 boxes and is built back from them. That place goes through with 4, and is built back. Then 2, and 1.
                   Each round only sees what the round before has left.
         For each level: how many different sets of boxes are there, and how many sentences stand alone? How near are two sentences that have the same
         set, and two of any? What is the nearest other sentence to the place that is built back? Do an English sentence and its French one, of
         2,000 pairs, have the same set?
         All of it is kept, for mathematics on it afterwards.

Why:     To see what is left of an ordinary sentence when it gets fewer and fewer boxes, and to keep every level for mathematics on it afterwards.

Expect:  (Claude, 31 December 2026, before it was run)
         sets      8: nearly all different. 4: 35,000. 2: 20,000. 1: 2,000.
         near      Two sentences with the same one box: 0.25, with the same two: 0.45. Any two: 0.00.
         nearest   With 8 the nearest sentence says about the same. With 4 still the subject. With 1 it is always the same few sentences.
         French    The same strongest box in 45% of the pairs, and the same two in 20%.
         again     Hardly different from cut: the same strongest box in 90%.
Result:  cut                  8        4        2        1
         missing              0.22     0.33     0.52     0.70
         different sets       39,943   39,538   29,593   1,953
         same set, how near   0.97     0.89     0.61     0.35     any two: 0.00
         French the same      0%       1%       12%      38%      mixed up: 0.0%
         its nearest sentence 86%      66%      36%      10%      is still in the first three
         "I was bitten on the leg by a dog" still finds "Tom's dog attacked me" with 2 boxes, and with 1 it finds "We have a black dog". The soaked floor
         ends at water, and playing with fire at a bonfire. But "He can't see a thing" ends at he: the strongest is not always what it is about.
         again is not the same as cut: the same 4 boxes in 60%, and the same one in 73%. It misses a little more at each step.

    python everyday.py          writes levels/everyday.pt, and data/levels.tsv to read

In everyday.pt, for all 40,000 sentences in the order of sentences.tsv:
    place                    40,000 x 1,024    where the reader put it, without what is usual
    cut, again: 8, 4, 2, 1   boxes             which ones, the strongest first
                             much              how much of each
                             built             40,000 x 1,024, the place that is built back from them
                             left              place - built: what is missing
    arrows                   2,048 x 1,024     where each box points: built = the sum of much x arrow
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "letgo")]
import encoder
from encoder import CARD, load, normalize, points, torch

LEVELS = 8, 4, 2, 1
SHOW = ("The floor was soaked with water.", "I was bitten on the leg by a dog.", "He can't see a thing.", "If you play with fire, you get burned.", "He failed the exam.", "I lost my key yesterday.")


def look(boxes, x, many):
    encoder.KEPT = many
    much = torch.cat([boxes(p).topk(many, 1).values for p in x.split(4096)])
    which = torch.cat([boxes(p).topk(many, 1).indices for p in x.split(4096)])
    built = torch.einsum("nk,nkd->nd", much, boxes.out[which])
    return {"boxes": which, "much": much, "built": built}


def levels(boxes, x):
    out = {"cut": {}, "again": {}}
    seen = x
    for many in LEVELS:
        out["cut"][many] = look(boxes, x, many)
        out["again"][many] = look(boxes, seen, many)
        seen = normalize(out["again"][many]["built"])
    return out


def sets(one):
    return [tuple(sorted(row)) for row in one["boxes"].tolist()]


def nearest(built, x, many=3):
    """The nearest other sentences."""
    out = []
    for i in range(0, len(x), 2048):
        s = normalize(built[i:i + 2048]) @ x.T
        s[torch.arange(len(s)), torch.arange(i, i + len(s))] = -9
        out.append(s.topk(many, 1).indices)
    return torch.cat(out)


if __name__ == "__main__":
    with torch.no_grad():
        boxes, usual, x = load()
        said = [line.split("\t")[1] for line in (HERE.parent / "sentences/sentences.tsv").read_text(encoding="utf-8").split("\n") if line]
        out = levels(boxes, x)

        from run import tatoeba   # letgo/run.py
        text, _, french, _ = tatoeba()
        pairs = [normalize(points([text[p[side]] for p in french]) - usual) for side in (0, 1)]
        pairs = [levels(boxes, normalize(p)) for p in pairs]

        near = {"place": nearest(x, x)}
        any_two = (x * x[torch.randperm(len(x), device=CARD)]).sum(1).mean()
        print(f"any two sentences: {any_two:.2f}")
        for way in out:
            for many in LEVELS:
                one = out[way][many]
                names = sets(one)
                often = Counter(names)
                first = {}
                pair = [(first[s], i) for i, s in enumerate(names) if first.setdefault(s, i) != i]
                together = (x[[a for a, _ in pair]] * x[[b for _, b in pair]]).sum(1).mean() if pair else float("nan")
                a, b = (sets(p[way][many]) for p in pairs)
                near[way, many] = nearest(one["built"], x)
                kept = (near[way, many] == near["place"][:, :1]).any(1).float().mean()
                missing = (x - one["built"]).square().sum(1).mean()
                print(f"LEVEL {way:5} {many}: missing {missing:.2f}   {len(often):6} different sets, {sum(n == 1 for n in often.values()):6} sentences alone, the biggest heap {max(often.values()):4}   same set, how near {together:.2f}   "
                      f"French the same {100 * sum(p == q for p, q in zip(a, b)) / len(a):3.0f}%, mixed up {100 * sum(p == q for p, q in zip(a, b[1:])) / len(a):.1f}%   its nearest sentence is still in the first three {100 * kept:.0f}%")
        same = [100 * (out["cut"][m]["boxes"].sort(1).values == out["again"][m]["boxes"].sort(1).values).all(1).float().mean().item() for m in LEVELS]
        print("cut and again give the same set:", {m: f"{s:.0f}%" for m, s in zip(LEVELS, same)})

        for s in SHOW:
            if s in said:
                i = said.index(s)
                print(f"\n{s}\n   the place: " + " | ".join(said[j] for j in near["place"][i].tolist()))
                for way in out:
                    for many in LEVELS:
                        print(f"   {way:5} {many}: " + " | ".join(said[j] for j in near[way, many][i].tolist()))

        small = lambda d: {k: (v.cpu().half() if v.is_floating_point() else v.cpu().short()) for k, v in d.items()}
        for way in out:
            for many in LEVELS:
                out[way][many]["left"] = x - out[way][many]["built"]
        torch.save({"place": x.cpu().half(), "arrows": boxes.out.cpu(), **{way: {m: small(d) for m, d in by.items()} for way, by in out.items()}}, HERE / "everyday.pt")
        with open(HERE.parent / "data/levels.tsv", "w", encoding="utf-8") as f:
            print("sentence", *(f"{way} {m}: boxes\t{way} {m}: nearest" for way in out for m in LEVELS), sep="\t", file=f)
            tables = {(way, m): (out[way][m]["boxes"].tolist(), out[way][m]["much"].tolist(), near[way, m][:, 0].tolist()) for way in out for m in LEVELS}
            for i, s in enumerate(said):
                print(s, *(" ".join(f"{b}:{v:.2f}" for b, v in zip(t[0][i], t[1][i])) + "\t" + said[t[2][i]] for t in tables.values()), sep="\t", file=f)
