"""
ONE SET OF BOXES FOR SIX LANGUAGES

What:    New boxes are raised on everyday sentences in English, French, German, Spanish, Russian and Mandarin, 15,000 of each. Nobody says which
         sentence is a translation of which. What a language always sounds like, its average, is taken off first.
         same      A sentence and its translation by a person, 1,000 pairs for each language, and none of them was used to raise the boxes. How many of
                   the 8 boxes are the same? With the boxes of the encoder, raised on English and French, and with the new ones. And for two sentences
                   that do not belong together.
         all       How many boxes hold something in all six languages?
         open      The strongest sentence of each language, for the boxes that are the most alive in all six.

Why:     Soaked, mouillée, trempé. If a box is a thing and not a word, then it does not matter in which language it is said.

Expect:  (Claude, 31 December 2026, before it was run)
         same      English and French boxes: 3.5 to 4 of 8, as before. The new ones: 4.5 to 5. Two that do not belong together: 0.1.
         all       1,800 of 2,048.
         open      In most boxes, the six sentences are about the same thing. In some, they only share a name or a sound.
Result:  all       1,761 of 2,048 boxes have at least 5 sentences in each of the six languages. 31 are in one language only.
                   This number means nothing: boxes in random directions have all six languages in 100% of the cases (controls.py).
         open      All 30 that were opened are about one thing in all six: thanking, hearing, happiness, looking for somebody, a hospital, wine,
                   not yet, oneself, wanting. They are in boxes.txt. Two are names: Tom, and Australia.
         same      With a translation 3.6 to 4.0 of 8, and the strongest one is the same in 47 to 56%. Two that do not belong together: 0.06 to 0.09.
                   The old boxes, which have only heard English and French, do the same in German, Spanish, Russian and Mandarin: 3.6 to 4.0.
                   So the reader already has the things in one place for all languages, and the boxes cut them out there.

    python run.py         needs the sentences and links of Tatoeba in data/tat. Keeps the boxes in six.pt
"""
import bz2
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import encoder
from encoder import CARD, Boxes, load, normalize, points, torch

LANGUAGES = {"eng": "English", "fra": "French", "deu": "German", "spa": "Spanish", "rus": "Russian", "cmn": "Mandarin"}
MANY, PAIRS = 15000, 1000
TAT = HERE.parent / "data/tat"


def sentences(language):
    out = {}
    for line in bz2.open(TAT / f"{language}.bz2", "rt", encoding="utf-8"):
        number, _, said = line.rstrip("\n").split("\t")
        if 8 <= len(said) * (3 if language == "cmn" else 1) <= 120:   # a sign of Mandarin is about three letters
            out[int(number)] = said
    return out


def read_all():
    """The sentences of each language with their places, and the pairs that are kept apart."""
    chance = random.Random(0)
    english = sentences("eng")
    text, pairs = {"eng": english}, {}
    for l in list(LANGUAGES)[1:]:
        text[l] = sentences(l)
        links = [tuple(map(int, line.split("\t"))) for line in bz2.open(TAT / f"eng-{l}_links.tsv.bz2", "rt")]
        pairs[l] = chance.sample([(a, b) for a, b in links if a in english and b in text[l]], PAIRS)
    apart = {"eng": {a for p in pairs.values() for a, _ in p}, **{l: {b for _, b in p} for l, p in pairs.items()}}
    said, place, usual = {}, {}, {}
    for l in LANGUAGES:
        ids = chance.sample(sorted(set(text[l]) - apart[l]), MANY)
        said[l] = [text[l][i] for i in ids]
        p = points(said[l])
        usual[l] = p.mean(0)   # how this language always sounds
        place[l] = normalize(p - usual[l])
        print(f"read {LANGUAGES[l]}", flush=True)
    return chance, english, text, pairs, said, place, usual


if __name__ == "__main__":
    with torch.no_grad():
        old, _, _ = load()
        chance, english, text, pairs, said, place, usual = read_all()
        x = torch.cat(list(place.values()))
        encoder.BOXES, encoder.KEPT = 2048, 8
        torch.manual_seed(0)
        new = Boxes(x)
        with torch.enable_grad():
            new.learn(x)
        torch.save({"boxes": new.state_dict(), "usual": usual, "many": 2048, "few": 8}, HERE / "six.pt")

        print("\nsame boxes of 8, for a sentence and its translation: the old ones, the new ones, and the new ones for two that do not belong together")
        for l, p in pairs.items():
            a = normalize(points([english[i] for i, _ in p]) - usual["eng"])
            b = normalize(points([text[l][j] for _, j in p]) - usual[l])
            both = lambda boxes, roll=0: ((boxes(a) > 0) & (boxes(b.roll(roll, 0)) > 0)).sum(1).float().mean().item()
            first = (new(a).argmax(1) == new(b).argmax(1)).float().mean().item()
            print(f"   English and {LANGUAGES[l]:9} {both(old):.1f}   {both(new):.1f}   {both(new, 1):.2f}      the strongest box is the same in {100 * first:.0f}%")

        much = {l: new(p) for l, p in place.items()}
        alive = torch.stack([(m > 0).sum(0) for m in much.values()])
        print(f"\n{(alive >= 5).all(0).sum()} of 2,048 boxes have 5 sentences or more in each of the six languages. {((alive >= 5).sum(0) == 1).sum()} boxes are in one language only")
        strong = torch.stack([m.topk(3, 0).values.mean(0) for m in much.values()]).min(0).values
        best = strong.topk(400).indices.tolist()
        for b in best[:6] + chance.sample(best[6:], 24):
            print(f"\nbox {b}", *(f"{LANGUAGES[l]:9} " + " | ".join(said[l][i] for i in much[l][:, b].topk(2).indices.tolist()) for l in LANGUAGES), sep="\n   ")
