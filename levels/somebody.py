"""
DOES IT END AT SOMEBODY?

What:    "He can't see a thing" has one box left at the end, and that box is he. How often does a sentence about somebody end there?
         A box is who when it goes away if only the person is changed, and everything else in the sentence stays: He lost his key, She lost her key.
         I lost my key, He lost his key. Everyday sentences that begin with he, she or I, and the boxes of the encoder.
         place     At which of the 8 places is who, 1 is the strongest?
         end       How many sentences end at who, and which ones are they?
         without   Who is taken out, and the strongest one that is left is looked at. i(x + y) in the sheet, 1.3.
         Control:  the last word of the sentence is exchanged with that of another sentence, and the person stays. Is the strongest box still there?

Why:     In everyday.py, "He can't see a thing" ended at he. In the sheet, 1.5, the observer i is at one end
         of i -> K -> K1 -> ... -> sigma, as the factor that is common to all of it. Squinting goes that way.

Expect:  (Claude, 31 December 2026, before it was run)
         end       10 to 15% of the sentences end at who. Mostly those with no thing in them: he can't see, he knew, she was late.
         place     Who is somewhere in the 8 in 70%, and mostly in the middle.
Result:                 end at who   in the first two places   sentences that begin with it, of 30,000
         she            44%          76%                       789
         he             29%          68%                       1,410
         I              8%           26%                       5,641
         Much more often than expected for he and she, and they are not only the ones without a thing: "She is capable of teaching both English and
         French" ends at she. The last word is exchanged: 24 to 30% lose their strongest box. So who counts as much as the last word.
         I is different. (This was looked at after the result, and there was no expectation.) The average sentence is taken off before the boxes, and
         I is in so many sentences that a part of it goes away with the average: the same 1,298 sentences lie 0.33 to one side with I, 0.39 with
         he and 0.44 with she. What is always there says nothing (1.9), and the observer is not written in its own episodes (2.2).
         Three people are not many, and there may be another reason.
         Places 7 and 8 mean nothing here: the weakest boxes change with any change.

    python somebody.py
"""
import random
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from encoder import load, normalize, points, torch

SHE = {"He": "She", "he": "she", "his": "her", "him": "her", "himself": "herself"}
HE = {"She": "He", "she": "he", "her": "his", "hers": "his", "herself": "himself"}
NOT_I = {"I": "He", "my": "his", "me": "him", "myself": "himself", "mine": "his"}
SAME_VERB = r"I (was|had|could|couldn't|can|can't|didn't|did|would|wouldn't|will|won't|should|must|might|never|lost|went|saw|got|found|took|made|came|ate|felt|thought|said|told|gave|left|bought|knew|heard|met|wanted|tried|used)\b"


def other(text, names):
    return re.sub(r"[A-Za-z]+(?:'[a-z]+)?", lambda m: names.get(m[0], m[0]), text)


if __name__ == "__main__":
    with torch.no_grad():
        boxes, usual, x = load()
        said = [line.split("\t") for line in (HERE.parent / "sentences/sentences.tsv").read_text(encoding="utf-8").split("\n") if line]
        english = [(i, t) for i, (language, t) in enumerate(said) if language == "eng"]
        groups = {"he, and then she": ([t for _, t in english if re.match(r"He\b(?!')", t)], SHE), "she, and then he": ([t for _, t in english if re.match(r"She\b(?!')", t)], HE),
                  "I, and then he": ([t for _, t in english if re.match(SAME_VERB, t)], NOT_I)}
        home = torch.cat([boxes(p) for p in x.split(4096)])
        shown = lambda b: " | ".join(said[i][1] for i in home[:, b].topk(3).indices.tolist())
        see = lambda texts: boxes(normalize(points(texts) - usual))
        for title, (texts, names) in groups.items():
            texts = [t for t in texts if len(t.split()) > 3]
            much, changed = see(texts), see([other(t, names) for t in texts])
            ends = [t.rsplit(" ", 1) for t in texts]
            last = [e[1] for e in ends]
            random.Random(0).shuffle(last)
            thing = see([f"{e[0]} {w}" for e, w in zip(ends, last)])
            order = much.argsort(1, descending=True)[:, :8]
            who = (much > 0) & ~(changed > 0)
            place = who.gather(1, order)
            end = place[:, 0]
            print(f"\n## {title}: {len(texts)} sentences. {100 * end.float().mean():.0f}% end at who. Control, the last word is another one: {100 * (~(thing > 0)).gather(1, order)[:, 0].float().mean():.0f}% lose their strongest box")
            print("   who, at place 1 to 8:", " ".join(f"{100 * p:.0f}%" for p in place.float().mean(0).tolist()), f"  somewhere: {100 * place.any(1).float().mean():.0f}%")
            often = Counter(order[end, 0].tolist())
            for b, n in often.most_common(3):
                print(f"   ends {n} times at box {b}: {shown(b)}")
            rows = [i for i in range(len(texts)) if end[i]]
            chance = random.Random(1)
            print("   ends at who:     ", " | ".join(texts[i] for i in chance.sample(rows, min(10, len(rows)))))
            print("   ends at a thing: ", " | ".join(texts[i] for i in chance.sample([i for i in range(len(texts)) if not end[i]], 10)))
            words = lambda keep: sum(len(texts[i].split()) for i in range(len(texts)) if bool(end[i]) == keep) / max(1, sum(bool(end[i]) == keep for i in range(len(texts))))
            print(f"   words in a sentence: {words(True):.1f} when it ends at who, {words(False):.1f} when not")
            for i in chance.sample(rows, min(5, len(rows))):
                left = much[i] * ~who[i]
                print(f"   without who: {texts[i]}  ->  {shown(left.argmax().item())}")

        print("\n## who is already in the average sentence, which is taken off before the boxes?")
        count = Counter(re.match(r"[A-Za-z]+", t)[0] for _, t in english if re.match(r"[A-Za-z]+", t))
        print("   sentences that begin with:", {w: count[w] for w in ("I", "He", "She", "You", "We", "They", "Tom")}, "of", len(english))
        texts = [t for t in groups["I, and then he"][0] if not re.search(r"\b(he|him|his|she|her)\b", t, re.I)]
        people = {"I": texts, "he": [other(t, NOT_I) for t in texts]}
        people["she"] = [other(t, SHE) for t in people["he"]]
        for w, these in people.items():
            p = points(these)
            much = boxes(normalize(p - usual))
            print(f"   the same {len(these)} sentences with {w:3}: how near to the average {(p @ normalize(usual, dim=0)).mean():.3f}, how far they all lie to one side of it {normalize(p - usual).mean(0).norm():.3f}")
