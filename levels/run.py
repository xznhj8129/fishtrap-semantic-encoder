"""
THE SAME THING WITH FEWER BOXES: LEVELS OF DETAIL

What:    fox       A sentence grows: a fox, a red fox, a little red fox... Are the boxes of the shorter one inside the longer one? With only the
                   strongest 1, 2, 4 or 8 of them, and against the longer sentence of another story.
         animal    Is the strongest box the broadest one? 1,000 pairs of WordNet: dog and animal. Do they meet, and do they meet in the strong ones?
         again     Another pass: what the boxes have explained is taken off, and what is missing goes through the same boxes again, 5 times.
         dolls     New boxes, raised so that the first 32 must do it alone, and the first 256, and the first 2,048. The broad ones must come first.
         meet      Two sentences. Only the boxes that they share are added up again, and that is a place on the globe. Which sentences are there?
                   The same for what only one of them has.
         sets      How much is lost when only the numbers of the boxes are kept, and not how strong they are?

Why:     With always 8 boxes, one thing can never be inside another: if A is in B, then A = B. But the sheet needs abc inside abcd (1.10, 1.11).
         So the same text is looked at again with fewer boxes. Levels of detail could also keep the number of boxes small:
         think with the broad ones, and open the fine ones only when it is needed.

Expect:  (Claude, 31 December 2026, before it was run)
         fox       The strongest box of the shorter sentence is in the longer one in 85%, all eight in 5%. In another story: 3%.
         animal    The strongest is not the broadest: the strongest one of fox is fox. The broad word's strongest box is among the boxes of the
                   narrow one in 25%, and 3% for a pair that does not belong together.
         again     Missing: 0.17, 0.10, 0.07. The later passes are crumbs that say nothing.
         dolls     It costs a little: missing 0.20 instead of 0.17. In the first 32 boxes, dog and animal meet in 60%, and a wrong pair in 15%.
         meet      What they share lands on something sensible in half of the cases. What only one has: less often.
         sets      The twins fall from 56% to about 48%.

Result:  The plain set has 8,192 boxes with 16 for each text. In brackets: another story, or a wrong pair.
         fox       Better than expected. Of the strongest 4 boxes of the shorter sentence, 99% (1%) are in the next longer one, and 78% (0%) in the one
                   that is four steps longer. All 4 are there in 95% of the cases, one step away. So abc is inside abcd, if the shorter one is looked at
                   with fewer boxes. Of the strongest 8, it is 86% (3%).
         animal    As expected, the strongest is not the broadest. The broad word's strongest box is in the narrow word in 15% (2%).
         again     Wrong: another pass finds nothing. 0.18, and after that 0.18. What is missing is not something that these boxes have a word for.
         dolls     They cost what was expected: 0.21 instead of 0.18. In the first 32, dog and animal meet in 67%, but a wrong pair in 47%: too broad.
                   The fox goes from broad to fine: something fast; an animal, small, afraid; red, in the woods, nervous; ran away.
                   The 32 broadest are about: this here, not, who did it, doing, work, where, gone, understanding, things, a mistake, when, death, weather,
                   moving, together, the same or different, rules, counting, oneself. And data, files, classes and networks: it was raised on code too.
         meet      Better than expected. The pilot could not see the runway, and the driver could not see the road in the fog: what they share is
                   "He can't see a thing". Claude judged that 7 of 8 make sense. Control: the plain average of two places is often near the same
                   sentence, but it mixes: for these two it is fog, and not being unable to see. The plain difference is as good as the one of the boxes.
         sets      Better than expected. The twins: 56% first with how strong the boxes are, 53% with only which ones. For the dolls 58% and 50%.
         Junk:     One box of the fox is about the letter x: toxemia, saxophone, Texarkana. Spelling still comes in.

Again:   Without the letters <|endoftext|> that were read after every text by mistake: the strongest 4 are in the next longer one in 98% (2%), and the
         strongest 8 in 88% (2%). The sets: 58% and 52%, for the dolls 61% and 52%. In the first 32 dolls, dog and animal meet in 39% (20%).
         The pilot and the driver still share "He can't see a thing". The box for the letter x was not looked for again.

    python run.py raise       raises the dolls (5 minutes), and keeps them in dolls.pt
    python run.py             everything else
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "depth"), str(HERE.parent)]
import encoder
from encoder import CARD, normalize, points, torch
import run as depth  # the experiment next door: what the boxes were raised on, and the twins

DOLLS = (32, 256, 2048, 8192)
STORIES = [s.split(" | ") for s in """A fox. | A red fox. | A little red fox. | A frightened little red fox. | A frightened little red fox running through the forest.
I took the pan. | I took the hot pan. | I took the hot pan with a towel. | I took the hot pan with a wet towel. | I took the hot pan out of the oven with a wet towel.
A dog ran. | A black dog ran. | A black dog ran across the street. | A black dog ran across the street in the rain. | A big black dog ran across the street in the rain last night.
She read a book. | She read an old book. | She read an old book to the children. | She read an old book to the children in the garden. | She read an old French book to the children in the garden.
He drove to work. | He drove to work in the snow. | He drove to work in the snow without a coat. | Yesterday he drove to work in the snow without a coat. | Yesterday he drove to work in the snow without a coat and lost his keys.
We ate cake. | We ate chocolate cake. | We ate chocolate cake at the beach. | We ate chocolate cake at the beach with our friends. | We ate chocolate cake at the beach with our friends and a guitar.
A plane landed. | A small plane landed. | A small plane landed on the water. | A small plane landed on the water at night. | A small plane landed on the water at night without lights.
The baby cried. | The baby cried all night. | The hungry baby cried all night. | The hungry baby cried all night in the train. | The hungry baby cried all night in the train to Montreal.
They bought a house. | They bought an old house. | They bought an old house near the river. | They bought an old house near the river for very little money. | They bought an old house without a roof near the river for very little money.
The drone flew. | The drone flew home. | The drone flew home with a low battery. | The drone flew home with a low battery against the wind. | The drone flew home over the lake with a low battery against the wind.""".split("\n")]
PAIRS = [("He burned his hand on the hot pan.", "She burned the dinner."), ("A frightened little red fox ran through the forest.", "The old wolf slept in the forest."), ("My friend just came in dripping wet.", "I spilled a glass of water on the floor."),
         ("The soldier came home from the war.", "My father came home from work."), ("The doctor gave me some pills.", "The mechanic repaired my car."), ("I lost my keys in the snow.", "I forgot my wallet at the restaurant."),
         ("The pilot could not see the runway.", "The driver could not see the road in the fog."), ("She is afraid of dogs.", "The boy was scared of the dark.")]


def boxes_of(file):
    kept = torch.load(file, map_location=CARD)
    encoder.BOXES, encoder.KEPT = kept["many"], kept["few"]
    boxes = encoder.Boxes(torch.randn(kept["many"], 1024, device=CARD))
    boxes.load_state_dict(kept["boxes"])
    return boxes


def strongest(much, k):
    """Only the strongest k are left."""
    best = much.topk(k, -1)
    return torch.zeros_like(much).scatter(-1, best.indices, best.values) > 0


def fox(boxes):
    x = depth.usual_from_home(points([t for s in STORIES for t in s])).reshape(len(STORIES), 5, -1)
    much = boxes(x.reshape(-1, 1024)).reshape(len(STORIES), 5, -1)
    print("how many of the strongest boxes of the shorter sentence are in the longer one (in that of another story)")
    for k in 1, 2, 4, 8:
        line = []
        for far in 1, 4:
            own, other, whole = [], [], []
            for short in range(5 - far):
                a, b = strongest(much[:, short], k), much[:, short + far] > 0
                own.append(100 * (a & b).sum(1) / k)
                whole.append((a & ~b).sum(1) == 0)
                other.append(100 * (a & b.roll(3, 0)).sum(1) / k)
            line.append(f"{far} step{'s' if far > 1 else ' '}: {torch.cat(own).mean():3.0f}% ({torch.cat(other).mean():.0f}%), all of them {100 * torch.cat(whole).float().mean():.0f}%")
        print(f"  strongest {k}:  " + "   ".join(line))


def animal(boxes, floors):
    import nltk
    nltk.data.path.insert(0, str(HERE.parent / "data/nltk"))
    from nltk.corpus import wordnet
    often = lambda s: sum(l.count() for l in s.lemmas())
    pairs = []
    for s in wordnet.all_synsets("n"):
        if often(s) >= 5 and "_" not in s.lemma_names()[0]:
            up = s.hypernym_paths()[0][::-1]
            for far in 1, 2, 3:
                if len(up) > far + 3 and often(up[far]) >= 2 and "_" not in up[far].lemma_names()[0]:
                    pairs.append((s.lemma_names()[0].lower(), up[far].lemma_names()[0].lower()))
    pairs = random.Random(0).sample([p for p in dict.fromkeys(pairs) if p[0] != p[1]], 1000)
    print(f"1,000 pairs of a narrow word and a broad one, such as {pairs[:5]}")
    a, b = (depth.off(points([f"a {w}" for w in side])) for side in zip(*pairs))
    a, b = boxes(a), boxes(b)
    wrong = b.roll(17, 0)
    top = strongest(b, 1)
    print(f"  the strongest box of the broad word is among those of the narrow one: {100 * (top & (a > 0)).any(1).float().mean():.0f}%, of a wrong pair {100 * (strongest(wrong, 1) & (a > 0)).any(1).float().mean():.0f}%")
    place = a.argsort(1, descending=True).argsort(1)[top][(top & (a > 0)).any(1)] + 1
    print(f"  where it is in the narrow one, 1 is the strongest: {[f'{n}: {100 * (place == n).float().mean():.0f}%' for n in (1, 2, 3, 4)]}")
    start = 0
    for end in floors:
        one, right, no = (m[:, start:end] > 0 for m in (a, b, wrong))
        print(f"  box {start:5} to {end:5}: they meet in {100 * (one & right).any(1).float().mean():3.0f}%, a wrong pair in {100 * (one & no).any(1).float().mean():3.0f}%.   A word has {one.sum(1).float().mean():.1f} of them")
        start = end


def again(boxes, x, sentences, inside):
    left, line = x, []
    for _ in range(5):
        left = left - boxes(left) @ boxes.out
        line.append(f"{left.square().sum(1).mean():.2f}")
    print("missing after each pass, on everyday sentences:", line)
    left = depth.usual_from_home(points([STORIES[0][-1]]))
    for n in range(4):
        much = boxes(left)
        print(f"  pass {n + 1} of {STORIES[0][-1]!r}: ", *(sentences[inside[:, b].argmax()] for b in much[0].topk(4).indices.tolist()), sep="\n      ")
        left = left - much @ boxes.out


def meet(boxes, x, sentences):
    flat = depth.usual_from_home(points([t for p in PAIRS for t in p])).reshape(len(PAIRS), 2, -1)
    for (one, other), pair in zip(PAIRS, flat):
        a, b = boxes(pair)
        print(f"\n  {one} + {other}")
        for title, much in ("both", torch.minimum(a, b)), ("only the first", a * (b == 0)), ("only the second", b * (a == 0)):
            place = much @ boxes.out
            where = (x @ normalize(place, dim=0)).topk(3).indices.tolist() if much.any() else []
            print(f"     {title:16} {(much > 0).sum():2} boxes:", *(sentences[i] for i in where), sep="  |  ")


def sets(boxes, kept):
    says, code = (depth.off(x) for x in kept["twin_x"][:2])
    right = torch.arange(len(says), device=CARD)
    a, b = boxes(says), boxes(code)
    for title, one, other in ("how strong they are", a, b), ("only which ones", (a > 0).float(), (b > 0).float()):
        print(f"  the twins, {title}: {depth.found(normalize(one), normalize(other), right)}")


if __name__ == "__main__":
    kept = torch.load(HERE.parent / "depth/depth.pt")
    if sys.argv[1:] == ["raise"]:
        learn, apart, everyday, home = depth.stock(kept)
        encoder.BOXES, encoder.KEPT, encoder.NESTED = DOLLS[-1], 16, DOLLS[:-1]
        torch.manual_seed(0)
        boxes = encoder.Boxes(learn)
        boxes.learn(learn)
        torch.save({"boxes": boxes.state_dict(), "many": DOLLS[-1], "few": 16}, HERE / "dolls.pt")
        sys.exit()
    sentences = [line.split("\t")[1] for line in (HERE.parent / "sentences/sentences.tsv").read_text(encoding="utf-8").split("\n") if line]
    with torch.no_grad():
        x = encoder.load()[2]
        for name, file in ("8,192 boxes, 16 for each", HERE.parent / "depth/raised_8192_16_0.pt"), ("the dolls: the same, and the first ones must do it alone", HERE / "dolls.pt"):
            boxes = boxes_of(file)
            inside = torch.cat([boxes(p) for p in x.split(4096)])
            print(f"\n######## {name}")
            for end in DOLLS:
                print(f"  only the first {end:5} boxes: missing {(x - inside[:, :end] @ boxes.out[:end]).square().sum(1).mean():.2f}, {(inside[:, :end] > 0).sum(1).float().mean():.1f} for each sentence")
            print("\n-- fox"); fox(boxes)
            print("\n-- animal"); animal(boxes, DOLLS)
            print("\n-- again"); again(boxes, x, sentences, inside)
            print("\n-- sets"); sets(boxes, kept)
            print("\n-- meet"); meet(boxes, x, sentences)
