"""
SQUINT: THE SAME THING, LESS AND LESS SHARP

What:    Three ways to take detail away, and only one knob in each:
         boxes       Only the strongest 16, 8, 4, 2 or 1 boxes are left.
         numbers     Only the first 1,024, 512, ... 32 numbers of the place on the map. Qwen was raised so that the first ones are the most important.
         squint      A place moves towards what is around it: the average of its nearest neighbours among 40,000 everyday sentences and all fields.
                     1 neighbour, then 4, 16, 64, 256. What a thing has alone goes away, and what it shares with the others stays.
         all         Sharp and blurred together: the scores of all steps of the squint are added up.
         Four questions, for each step:
         up          1,000 pairs of WordNet, dog and animal. Is the broad word closer to the narrow one than the broad word of another pair is?
         concept     A representation of OCCID looks for the concept that its author put it under: volts, and electric potential.
         whole       A model of OCCID looks for its message in MAVLink and MSP.
         fields      A field of MSP looks for the same in MAVLink. INAV is the judge.

Why:     The same input with fewer boxes, or changed by some other transformation of the map. In the sheet, 1.10: squint, and the details
         are gone, but the pattern stands out. If that is true here, then a broad question is answered better by a blurred place, and a sharp
         question by a sharp one.

Expect:  (Claude, 31 December 2026, before it was run)
         boxes       fields and whole fall at once. up falls least: 4 boxes are nearly as good as 16.
         numbers     everything stays down to 128, and breaks at 32.
         squint      up and concept get better until 4 or 16 neighbours, and then fall. fields only gets worse.
         all         the best of all for concept and whole, by 5.
Result:  Mostly wrong. 25 models are asked, so 4% is one question. First, in %:
                                    up    concept   whole   fields
         sharp                      83    33        64      69
         first 128 of the numbers   82    30        56      66
         first 32                   77    26        40      49
         squint, 4 neighbours       82    27        48      62
         squint, 64                 82    27        60      38
         all: sharp, 4, 16 and 64   83    31        72      71
         boxes, strongest 16        70    31        60      69
         boxes, strongest 4         60    25        52      60
         boxes, strongest 1         52    11         8      26
         dolls, strongest 16        76    29        72      59
         dolls, strongest 4         66    24        44      38
         A blurred place is not better for a broad question: it is only less sharp. So on this map, broad is not the same as blurred.
         All together is the best for whole and fields, but only by two questions. 128 numbers hold nearly as much as 1,024.
         The dolls, raised from broad to fine, are better than the other boxes for up (76 and 70) and whole, and worse for fields.
         4 boxes keep most of what 16 have. With 1 it breaks.

    python squint.py
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
sys.path.insert(0, ENCODER + "/levels")
import random
from through import *
import occid


def pairs():
    import nltk
    nltk.data.path.insert(0, WORK + "/nltk")
    from nltk.corpus import wordnet
    often = lambda s: sum(l.count() for l in s.lemmas())
    out = []
    for s in wordnet.all_synsets("n"):
        if often(s) >= 5 and "_" not in s.lemma_names()[0]:
            up = s.hypernym_paths()[0][::-1]
            for far in 1, 2, 3:
                if len(up) > far + 3 and often(up[far]) >= 2 and "_" not in up[far].lemma_names()[0]:
                    out.append((s.lemma_names()[0].lower(), up[far].lemma_names()[0].lower()))
    return random.Random(0).sample([p for p in dict.fromkeys(out) if p[0] != p[1]], 1000)


def strongest(much, k):
    best = much.topk(k, 1)
    return torch.zeros_like(much).scatter(1, best.indices, best.values)


if __name__ == "__main__":
    with torch.no_grad():
        models = occid.core()[0]
        children = [m for m, v in models.items() if v.get("parent") in models]
        parents = list(dict.fromkeys(models[m]["parent"] for m in children))
        children = [m for m in children if m not in parents]
        up = torch.tensor([parents.index(models[m]["parent"]) for m in children], device=CARD)
        usual = points([occid.whole(models, m) for m in models]).mean(0)
        said = pairs()
        narrow, broad = (points([f"a {w}" for w in side]) for side in zip(*said))
        mean = torch.cat([narrow, broad]).mean(0)
        line = torch.empty(len(NAMES), 1024, device=CARD)
        for rows in PROTOCOLS.values():
            line[rows] = switch.cen(switch.Z["line"][0], rows.cpu())
        _, _, ours, messages_ = occid.whole_things(models)
        x = {"narrow": normalize(narrow - mean), "broad": normalize(broad - mean), "child": normalize(points([occid.hum(m) for m in children]) - usual),
             "parent": normalize(points([occid.hum(m) for m in parents]) - usual), "ours": ours, "messages": messages_, "line": line}
        around = torch.cat([torch.load(f"{ENCODER}/boxes.pt", map_location=CARD)["x"], line])

        def score(a, b):
            return normalize(a) @ normalize(b).T

        def ask(title, sees):
            """sees: a list of ways to look. Their scores are added up."""
            s = sum(score(*(see(x[n]) for n in ("narrow", "broad"))) for see in sees)
            own = s.diag()[:, None]
            higher = 100 * (((own > s).float() + (own == s).float() / 2).sum(1) - 0.5).mean() / (len(s) - 1)   # the same is half
            c = sum(score(*(see(x[n]) for n in ("child", "parent"))) for see in sees)
            order = c.topk(3, 1).indices == up[:, None]
            # the other two questions want places: for more than one way to look, they are put next to each other
            side = lambda n: torch.cat([normalize(see(x[n])) for see in sees], 1)
            print(f"SEE {title:28} up {higher:3.0f}   concept {100 * order[:, 0].float().mean():3.0f} / {100 * order.any(1).float().mean():3.0f}   {occid.found(side('ours'), side('messages'), False)}   fields {fields(side('line'))}", flush=True)

        def squint(k):
            def see(v):
                out = []
                for part in v.split(512):
                    near = (part @ around.T).topk(k, 1).indices
                    out.append(normalize(part + around[near].mean(1) * k ** 0.5))   # the more neighbours, the less is left of itself
                return torch.cat(out)
            return see

        ask("sharp", [lambda v: v])
        for n in 512, 256, 128, 64, 32, 16:
            ask(f"the first {n} numbers", [lambda v, n=n: v[:, :n]])
        for k in 1, 4, 16, 64, 256:
            ask(f"squint, {k} neighbours", [squint(k)])
        ask("all: sharp, 4, 16, 64", [lambda v: v, squint(4), squint(16), squint(64)])
        for file in "depth/raised_8192_16_0.pt", "levels/dolls.pt":
            boxes = raised_before(file)
            for k in 16, 8, 4, 2, 1:
                ask(f"{'dolls' if 'dolls' in file else 'boxes'}, strongest {k}", [lambda v, k=k: strongest(boxes(v), k)])
            ask("   all of these", [lambda v, k=k: strongest(boxes(v), k) for k in (16, 8, 4, 2, 1)])
            if "dolls" in file:
                for end in 32, 256, 2048, 8192:
                    ask(f"dolls, only the first {end}", [lambda v, end=end: boxes(v)[:, :end]])
                ask("   all of these", [lambda v, end=end: boxes(v)[:, :end] for end in (32, 256, 2048, 8192)])
