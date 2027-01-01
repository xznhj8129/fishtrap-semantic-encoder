"""
LET GO OF THE WORD

What:    The boxes are raised on pairs: the same thing in other words. One sentence goes in, and its boxes must build the place of the other one.
         The pairs are sentences of Tatoeba that people translated, and two English sentences that have one French translation, with few words in
         common: "He faces deportation" and "He's in danger of being evicted". Control: new boxes from the same texts, but nobody says what belongs
         together.
         french    An English sentence that it never met: is its French one the closest, of 2,000? Only which boxes, as the engine would get them.
         other     The same for two English sentences with few words in common, of 1,000.
         senses    WordNet has sentences for each meaning of a word. Do two sentences with the same meaning of pitch share more than two with another
                   meaning? A coin: 50%. The word itself is in all of them.
         troubles  The 120 troubles of sentences/doors2.py.
         fields, in message, whole    The drones: a field alone, a field with its message, and a whole model of OCCID that looks for its message.
         missing   Everyday sentences that it never met.

Why:     The boxes of the protocols are often one word and not one thing: the pitch of a plane, a sales pitch and a tent. Nothing in how the boxes are
         raised tells them to let go of the word. Zhuangzi: "Words exist because of meaning; once you've gotten the meaning, you can forget the words."
         No pair comes from the protocols, so the drones are a fair test.

Expect:  (Claude, 31 December 2026, before it was run) From the control to the pairs, only which boxes:
         french 60% to 80%, other 30% to 45%, senses 58% to 63%, troubles 50% to 55% first, fields 45% to 50%, in message 50% to 55%,
         whole 50% to 55%. Missing gets worse, 0.25 to 0.32: that is the price.
Result:  It did not work for what it was for. First, in %, only which boxes:
                       french  other  senses  troubles  fields  in message  whole   missing
         the place     96      63     68      65        69      31          64
         control       87      54     62      49        60      18          44      0.20
         pairs         92      59     60      48        50      26          36      0.28
         It learned what the pairs taught: French and English, and other words. But it did not learn to tell the meanings of one word apart, and for
         the drones it got worse. It misses more, and the pairs are all everyday sentences.
         A field that is read together with its message does much worse too, for finding the same meaning: 31 instead of 69 for the place.

    python run.py          after depth/run.py read and protocols/igor.py. Needs the links between eng and fra of Tatoeba in data/tat
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import bz2
import json
import random
import zipfile
from collections import defaultdict
from through import *
import occid

PAIRS, FRENCH, OTHER = 60000, 2000, 1000   # to learn from, and kept apart
MANY, FEW = 8192, 16


def tatoeba():
    """Pairs to learn from, and pairs that are kept apart: no sentence is in both."""
    chance = random.Random(0)
    text = {}
    for language in "eng", "fra":
        for line in bz2.open(f"tat/{language}.bz2", "rt", encoding="utf-8"):
            number, _, said = line.rstrip("\n").split("\t")
            text[int(number)] = said
    links = [tuple(map(int, line.split("\t"))) for line in bz2.open("tat/eng-fra_links.tsv.bz2", "rt")]
    links = [(a, b) for a, b in links if a in text and b in text and len(text[a]) > 15]
    chance.shuffle(links)
    english = defaultdict(list)
    for a, b in links:
        english[b].append(a)
    bag = lambda i: set(re.findall(r"[a-z']+", text[i].lower()))
    other = [(x, y) for group in english.values() for n, x in enumerate(group) for y in group[:n] if len(bag(x) & bag(y)) <= 0.3 * min(len(bag(x)), len(bag(y)))]
    chance.shuffle(other)

    def apart(pairs, many, used):
        kept = []
        for a, b in pairs:
            if a not in used and b not in used:
                kept.append((a, b))
                used |= {a, b}
            if len(kept) == many:
                return kept
    used = set()
    asked_other, asked_french = apart(other, OTHER, used), apart(links, FRENCH, used)
    near = {b for a in used for b in english.get(a, ())} | used   # another translation of a sentence that is kept apart is too near
    learn = [p for p in links if not near & set(p)][:PAIRS] + [p for p in other if not near & set(p)]
    return text, learn, asked_french, asked_other


def senses():
    """For each word: two sentences with the same meaning, and one with another."""
    said = defaultdict(lambda: defaultdict(list))
    store = zipfile.ZipFile("nltk/corpora/wordnet.zip")
    for kind in "noun", "verb", "adj", "adv":
        for line in store.read(f"wordnet/data.{kind}").decode().split("\n"):
            if line.startswith("  ") or "|" not in line:
                continue
            head, about = line.split("|", 1)
            head = head.split()
            words = [head[4 + 2 * i].lower().split("(")[0] for i in range(int(head[3], 16))]
            for sentence in re.findall(r'"([^"]{15,})"', about):
                for w in words:
                    if "_" not in w and re.search(rf"\b{re.escape(w)}\b", sentence.lower()):
                        said[w][head[0] + kind].append(sentence)
    chance = random.Random(0)
    out = []
    for w, by in sorted(said.items()):
        twice = [s for s, v in by.items() if len(set(v)) > 1]
        if twice and len(by) > 1:
            s = chance.choice(twice)
            one, two = chance.sample(sorted(set(by[s])), 2)
            out.append((one, two, chance.choice(by[chance.choice([t for t in by if t != s])])))
    return out


def partner(a, b):
    return 100 * ((normalize(a) @ normalize(b).T).argmax(1) == torch.arange(len(a), device=CARD)).float().mean().item()


if __name__ == "__main__":
    with torch.no_grad():
        text, learn, french, other = tatoeba()
        meanings = senses()
        print(f"{len(learn)=} {len(french)=} {len(other)=} {len(meanings)=}", flush=True)
        at = {i: n for n, i in enumerate(dict.fromkeys(i for p in learn + french + other for i in p))}
        ids = list(at)
        x = points([text[i] for i in ids])
        speaks = torch.zeros(len(ids), dtype=torch.bool, device=CARD)
        speaks[[at[b] for _, b in learn[:PAIRS] + french]] = True   # the second one is the French one
        for language in speaks.unique():   # what each language always says is taken off
            x[speaks == language] -= x[speaks == language].mean(0)
        x = normalize(x)
        pick = lambda pairs: x[torch.tensor([[at[a], at[b]] for a, b in pairs], device=CARD)]
        same, french, other = pick(learn), pick(french), pick(other)

        usual = torch.load(f"{ENCODER}/boxes.pt", map_location=CARD)["usual"]
        three = normalize(points([s for m in meanings for s in m]) - usual).reshape(-1, 3, 1024)
        kept = json.loads(Path("enc.json").read_text())
        trouble, right = points(kept["s"]), torch.tensor(kept["gd"], device=CARD)
        n = kept["n"]
        trouble = [normalize(t - t.mean(0)) for t in (trouble[:n], trouble[n:n + len(right)])]
        place = {}
        for name in "line", "ins":
            place[name] = torch.empty(len(NAMES), 1024, device=CARD)
            for rows in PROTOCOLS.values():
                place[name][rows] = switch.cen(switch.Z[name][0], rows.cpu())
        told, heard, ours, messages_ = occid.whole_things(occid.core()[0])
        world, _, everyday, home = depth.stock(torch.load(f"{ENCODER}/depth/depth.pt"))

        def ask(title, cut):
            a, b = cut(french[:, 0]), cut(french[:, 1])
            c, d = cut(other[:, 0]), cut(other[:, 1])
            one, two, no = (normalize(cut(three[:, i])) for i in range(3))
            mine, wrong = (one * two).sum(1), (one * no).sum(1)
            sense = 100 * ((mine > wrong).float() + (mine == wrong).float() / 2).mean()
            t = normalize(cut(trouble[1])) @ normalize(cut(trouble[0])).T
            t = 100 * (t.argmax(1) == right).float().mean()
            print(f"ASK {title:34} french {partner(a, b):3.0f}   other {partner(c, d):3.0f}   senses {sense:3.0f}   troubles {t:3.0f}   fields {fields(cut(place['line']))}   in message {fields(cut(place['ins']))}   whole {occid.found(cut(ours), cut(messages_), False)[7:]}", flush=True)

        ask("the place on the map", lambda v: v)
        start = torch.cat([world, same.reshape(-1, 1024)])
        for title, pairs in ("control: the same texts", None), ("the same thing in other words", same):
            encoder.BOXES, encoder.KEPT = MANY, FEW
            torch.manual_seed(0)
            boxes = Boxes(start)
            with torch.enable_grad():
                boxes.learn(start, pairs)
            ask(title + ", how strong", boxes)
            ask(title + ", only which", lambda v: (boxes(v) > 0).float())
            e = everyday[home[:4000]]
            print(f"    missing {(e - boxes(e) @ boxes.out).square().sum(1).mean():.2f}", flush=True)
            torch.save({"boxes": boxes.state_dict(), "many": MANY, "few": FEW}, f"{ENCODER}/letgo/{'pairs' if pairs is not None else 'control'}.pt")
