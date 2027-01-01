"""
THE DRONE PROTOCOLS GO THROUGH THE BOXES

What:    Every field of CoT, MSP and MAVLink, only what it does and never its name, goes through the encoder and becomes a few boxes. With five sets
         of boxes: raised on everyday sentences, on documents and code too (2,048 and 8,192 of them), and on the fields themselves too.
         missing   How much of a field do the boxes miss? Only for fields that no set was raised on.
         judge     INAV writes some variables to both MSP and MAVLink. Is the right MAVLink field the closest? By the place on the map, by how
                   strong the boxes are, and by only which boxes.
         message   A message is the list of all boxes of its fields, as a line in the memory. Is the right MAVLink message the closest?
         minus     Latitude and longitude of MSP: what is only in the one? Is that also what is only in the one in MAVLink, and not the other way round?
         boxes     Which boxes have fields of all three protocols, and which everyday sentences are in there with them?

Why:     Until now the protocols only used the reader, and went around the boxes. The engine can only work with boxes: a thing is there, or it is not.

Expect:  (Claude, 31 December 2026, before it was run)
         missing   everyday 0.80, documents and code 0.65, with the fields 0.30.
         judge     the same meaning first: the place 60%, the everyday boxes 30%, documents and code 40%, with the fields 50%. Only which: 3 less.
         message   the place 40% first, and the best boxes 35%.
         minus     the right way round in 80% for the place, and 70% for the boxes.
         boxes     A few hundred boxes have all three. Some hold an everyday sentence about the same thing, such as a height or a battery.
Result:  In %, first / in the first three. The sets with many boxes change by about 5 when they are raised again.
                                       fields    only which   messages   minus, right way round   missing
         only the words, no encoder    57 / 75                 5 / 38    88
         the place on the map          69 / 87                24 / 67    97
         everyday boxes                49 / 63    49 / 66     10 / 43    88                       0.78
         documents and code too        59 / 79    46 / 63     24 / 57    87                       0.38
         the same, 16 of 8,192         69 / 81    43 / 69     19 / 57    89                       0.29
         the fields too                60 / 78    41 / 72     19 / 33    88                       0.30
         the same, 16 of 8,192         62 / 79    46 / 74     24 / 57    91                       0.20
         The boxes are better than expected, and still not good: the control with only the words was added after the first results, and it is as good.
         As the engine would get them, only which box, they are worse than the words: 41 to 49, and 57. The place is better than the words.
         492 of 8,192 boxes have fields of all three. Some are one thing: callsign and "Do you have a call sign?", a height and the air that gets
         thin up there. Many are only one word: the pitch of a plane with a sales pitch and a tent, a radio band with a music band, a major
         version with a major in the army. Latitude has no box that longitude does not have.
         Messages: only 21, so 5% is one message.

    python through.py          after igor.py, which reads the fields
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
sys.path.insert(0, ENCODER + "/depth")
import encoder
from encoder import *
import run as depth
import switch
from math import log

PROTOCOLS = {p: torch.tensor(switch.I[p], device=CARD) for p in ("CoT", "MSP", "MAV")}
NAMES, DOES = switch.nm, [g[3] for g in switch.G]


def raised_before(file):
    kept = torch.load(f"{ENCODER}/{file}", map_location=CARD)
    encoder.BOXES, encoder.KEPT = kept.get("many", 2048), kept.get("few", 8)
    boxes = Boxes(torch.randn(encoder.BOXES, 1024, device=CARD))
    boxes.load_state_dict(kept["boxes"])
    return boxes


def raise_on(learn, many, few):
    encoder.BOXES, encoder.KEPT = many, few
    torch.manual_seed(0)
    boxes = Boxes(learn)
    with torch.enable_grad():
        boxes.learn(learn)
    return boxes


def nearest(a, b):
    """A thing that is near to everything is near to nothing. The same for all, so that only the boxes make the difference."""
    s = normalize(a) @ normalize(b).T
    return 2 * s - s.topk(10, 1).values.mean(1, keepdim=True) - s.topk(10, 0).values.mean(0, keepdim=True)


def fields(a):
    (_, first), (_, three), _ = switch.judge(nearest(a[PROTOCOLS["MSP"]], a[PROTOCOLS["MAV"]]))  # the same meaning, in any message
    return f"{100 * first / len(switch.row):3.0f} / {100 * three / len(switch.row):3.0f}"


WHERE = list(dict.fromkeys((g[0], g[1]) for g in switch.G))
OF = torch.tensor([WHERE.index((g[0], g[1])) for g in switch.G], device=CARD)
RIGHT = {}   # MSP message: the MAVLink messages that INAV writes the same variables to
for k, (partners, _) in switch.KEY.items():
    if k in switch.at:
        RIGHT.setdefault(k.split(".")[0], set()).update(p.split(".")[0] for p in partners.split())


def words(texts=DOES):
    """The control, with no encoder: a field is the list of the words in its description, and a word that is everywhere counts little."""
    bags = [set(re.findall(r"[a-z]{2,}", d.lower())) for d in texts]
    often = Counter(w for b in bags for w in b)
    at = {w: i for i, w in enumerate(often)}
    out = torch.zeros(len(texts), len(at), device=CARD)
    for i, b in enumerate(bags):
        for w in b:
            out[i, at[w]] = log(len(texts) / often[w])
    return out


def messages(a, boxed):
    whole = torch.zeros(len(WHERE), a.shape[1], device=CARD).index_add(0, OF, (a > 0).float() if boxed else a)
    if boxed:  # in it, or not. A box that is in every message says nothing
        whole = (whole > 0).float()
        whole = whole * torch.log(len(WHERE) / whole.sum(0).clamp(min=1)).sqrt()
    here = [i for i, (p, m) in enumerate(WHERE) if p == "MSP" and m in RIGHT]
    there = [i for i, (p, _) in enumerate(WHERE) if p == "MAV"]
    order = (normalize(whole[here]) @ normalize(whole[there]).T).topk(3, 1).indices.tolist()
    hit = [[WHERE[there[j]][1] in RIGHT[WHERE[i][1]] for j in o] for i, o in zip(here, order)]
    return f"{100 * sum(h[0] for h in hit) / len(hit):3.0f} / {100 * sum(any(h) for h in hit) / len(hit):3.0f}"


def quadruples():
    """Two fields of one MSP message, and their two partners in one MAVLink message."""
    known = [k for k in switch.KEY if k in switch.at]
    for i, k in enumerate(known):
        for other in known[:i]:
            if k.split(".")[0] == other.split(".")[0]:
                one, two = ({p.split(".")[0]: p for p in switch.KEY[q][0].split() if p in switch.at} for q in (k, other))
                both = [m for m in one if m in two and one[m] != two[m]]
                if both:
                    yield [switch.at[n] for n in (k, other, one[both[0]], two[both[0]])]


FOUR = torch.tensor(list(quadruples()), device=CARD)


def minus(a, boxed):
    a, b, c, d = (a[FOUR[:, i]] for i in range(4))
    if boxed:
        a, b, c, d = (v > 0 for v in (a, b, c, d))
        meet = lambda p, q, r, t: (p & ~q & r & ~t).sum(1)
        score = meet(a, b, c, d) + meet(b, a, d, c) - meet(a, b, d, c) - meet(b, a, c, d)
    else:
        score = ((a - b) * (c - d)).sum(1)
    return f"{100 * (score > 0).float().mean():3.0f} right, {100 * (score < 0).float().mean():3.0f} the other way round"


def show(boxes, x, many=45):
    """The boxes that are strong in all three protocols, and the everyday sentences that are the most in them."""
    everyday = torch.load(f"{ENCODER}/boxes.pt", map_location=CARD)["x"]
    said = [line.split("\t")[1] for line in Path(ENCODER, "sentences/sentences.tsv").read_text(encoding="utf-8").split("\n") if line]
    much, home = boxes(x), torch.cat([boxes(p) for p in everyday.split(4096)])
    strong = torch.stack([much[rows].max(0).values for rows in PROTOCOLS.values()]).min(0).values
    print(f"{(strong > 0).sum()} of {len(strong)} boxes have fields of all three")
    for b in strong.topk(many).indices.tolist():
        print(f"\nbox {b}")
        for p, rows in PROTOCOLS.items():
            best = much[rows, b].topk(3)
            print(f"   {p}  ", *(f"{NAMES[rows[i]]}: {DOES[rows[i]][:70]}" for v, i in zip(*best) if v > 0), sep="  |  ")
        print("   home ", *(said[i] for i in home[:, b].topk(3).indices.tolist() if home[i, b] > 0), sep="  |  ")

    print("\nOnly in the first one, and the same in MSP and in MAVLink")
    for pair in "MSP_RAW_GPS.latitude MSP_RAW_GPS.longitude", "MSP_ATTITUDE.roll MSP_ATTITUDE.pitch", "MSP_ANALOG.vbat MSP_ANALOG.amperage", "MSP_RAW_GPS.speed MSP_RAW_GPS.altitude", "MSP2_ADSB_VEHICLE.callsign MSP2_ADSB_VEHICLE.icao":
        one, other = (switch.at[n] for n in pair.split())
        for a, b, c, d in FOUR.tolist():
            if {a, b} == {one, other}:
                if a != one:
                    a, b, c, d = b, a, d, c
                for p, q, r, t in (a, b, c, d), (b, a, d, c):
                    these = ((much[p] > 0) & ~(much[q] > 0) & (much[r] > 0) & ~(much[t] > 0)).nonzero().flatten().tolist()
                    print(f"\n{NAMES[p]} without {NAMES[q]}, {NAMES[r]} without {NAMES[t]}", *(f"{box}: " + " | ".join(said[i] for i in home[:, box].topk(3).indices.tolist() if home[i, box] > 0) for box in these), sep="\n      ")


if __name__ == "__main__":
    with torch.no_grad():
        place = torch.empty(len(NAMES), 1024, device=CARD)
        for rows in PROTOCOLS.values():
            place[rows] = switch.cen(switch.Z["line"][0], rows.cpu())
        once = list({t: i for i, t in enumerate(DOES)}.values())
        order = torch.randperm(len(once), generator=torch.Generator().manual_seed(0))
        once = torch.tensor(once)[order].to(CARD)
        apart, mine = place[once[:len(once) // 10]], place[once[len(once) // 10:]]
        world = depth.stock(torch.load(f"{ENCODER}/depth/depth.pt"))[0]
        print(f"{len(NAMES)=} {len(once)=} {len(apart)=} {len(world)=} {len(switch.row)=} {len(RIGHT)=} {len(FOUR)=}")
        sets = {
            "the place on the map": None,
            "everyday, 8 of 2,048": lambda: raised_before("boxes.pt"),
            "and documents and code, 8 of 2,048": lambda: raised_before("depth/raised_2048_8_0.pt"),
            "the same, 16 of 8,192": lambda: raised_before("depth/raised_8192_16_0.pt"),
            "and the fields, 8 of 2,048": lambda: raise_on(torch.cat([world, mine]), 2048, 8),
            "the same, 16 of 8,192 ": lambda: raise_on(torch.cat([world, mine]), 8192, 16),
        }
        print("In %, first / in the first three")
        bags = words()
        print(f"SET {'only the words, no encoder':36} fields {fields(bags)}    messages {messages(bags, True)}    minus {minus(bags, True)}")
        for title, get in sets.items():
            if get is None:
                print(f"SET {title:36} fields {fields(place)}    messages {messages(place, False)}    minus {minus(place, False)}")
                continue
            boxes = get()
            much = boxes(place)
            less = (apart - boxes(apart) @ boxes.out).square().sum(1).mean()
            print(f"SET {title:36} fields {fields(much)}, only which {fields((much > 0).float())}    messages {messages(much, True)}    minus {minus(much, True)}    missing {less:.2f}", flush=True)
        show(boxes, place)
