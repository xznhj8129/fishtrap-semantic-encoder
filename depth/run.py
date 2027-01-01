"""
HOW DEEP DOES IT GO?

What:    Long texts and code are cut up, from the whole file down to one word. Every chip goes through the same encoder.
         thread    Given one chip, is it found out what it was cut from? From each floor to each floor above it.
         twins     A function, and the sentence that explains it, are one thing in two languages. Do they find each other?
                   Also when the function has lost its own name, and when every name and every text in it is scrambled.
         missing   How much of a chip do 8 boxes miss, on each floor?

Why:     The encoder was raised on short everyday sentences. If it is a universal chipper, the size and the kind of what goes in
         should not matter. This shows on which floor a thing still knows what it is about, and where only the word is left.
         The scrambled code asks whether the encoder reads what a function does, or only the names that somebody gave it.

Expect:  (written by Claude on 31 December 2026, while the texts were being read, before any result)
         thread    The thread holds down to one line or sentence: first in about 40% for its function or section.
                   It breaks at the last floor: a single word or name finds its function in less than 5%.
                   One floor up is easier than four floors up. The boxes do about half as well as the smear.
         twins     The code as it is: about 60% first. Without its own name: 45%. Scrambled: about 5%.
                   So: mostly the names. If the scrambled code does much better than luck, there is something under the names.
         missing   More for code than for text, and more for big chips than for small ones.

Result:  143 files, 475,699 chips, 123,247 of them read. First, in %. Smear is the place on the map, and boxes are 8 boxes.
         thread    line -> function (of 6,906): smear 20, boxes 7. sentence -> section (of 1,179): 16 and 5. sentence -> paragraph: 37 and 22.
                   One word or name -> what it was cut from: 3. It holds down to a line, half as well as expected, and breaks at the word.
         twins     as it is 67, without its own name 50, scrambled 2 (luck 0.05). It reads the names. Under them there is almost nothing.
         missing   text 0.65 to 0.73, code 0.76 to 0.85, and 0.23 for the everyday sentences it was raised on. It did not know this world.

Then:    raised    The boxes of the encoder come from everyday sentences only. Now they are raised on those and on all of this, with one chip
                   in ten kept apart. Then the same questions again, for 2,048 boxes with 8 for each chip, and for 8,192 with 16.
Expect:  (Claude, after the first results and before this one) On chips that they never met, the new boxes miss about 0.40 instead of 0.65 to 0.85,
         and on everyday sentences a little more than the old ones: 0.27 instead of 0.23. The twins: 40% first instead of 33%, and 50% with 16 boxes.
Result:  Much better than expected. Missing, on chips that it never met: code lines 0.24, functions 0.26, sentences 0.32, everyday 0.33.
         With 16 of 8,192: 0.16, 0.17, 0.21 and 0.24. The twins, first: 53 with 8 boxes and 56 with 16, instead of 33.
         836 of the 2,048 boxes have at least 5 chips in all of these: everyday sentences, documents, functions and lines of code.
         Some of those are one thing: "I think it can be deleted" and unlink(self.name). Some are only one word: "They are in the same class"
         and a class in Python.

    python run.py raised

Again:   On 31 December every text was read with the letters <|endoftext|> after it, by mistake. All numbers above have that. Without it, for the same
         chips: line -> function 20, name -> function 3, sentence -> section 17. The twins 68, 53 and 3. Raised: 54 with 8 boxes and 58 with 16,
         missing 0.27 and 0.17 for functions. No limit: about 1,520 boxes. With a price: 29 to 38 and 96 to 141. So nothing changes.

Then:    free      No 8. No upper limit at all. And because that may take everything, also with no limit
                   but a small price for each box, 0.05 and 0.15. How many boxes does a word take, or a function? Something is added to a
                   sentence 15 times: are the old boxes still there (abc, abcd)?
Expect:  (Claude, before it was run)
         No limit, no price: hundreds of boxes for each chip, a word as many as a page, and nearly nothing missing (0.02). It is the smear again,
         under another name: the twins as good as the smear, about 65% first, and no box means anything.
         With a price: 5 to 40 boxes, and a word takes fewer than a paragraph. About 70% of the old boxes stay when something is added.
         The twins about 55% first.
Result:                       a chip takes    missing (function)   twins first   old boxes still there   two that do not belong together share
         8 of 2,048           8               0.26                 53            (38% lost, other set)   1.5%
         16 of 8,192          16              0.17                 56            not measured            1.0%
         no limit, price 0.15 about 30 to 40  0.28                 53            62%                     4.1%
         no limit, price 0.05 about 100 to 140 0.18                58            62%                     8.2%
         no limit, no price   about 1,320     0.00                 65            99%                     98.8%
         With no limit and no price, nearly every box is on for every chip: 98%. What is always there says nothing. It is the smear again.
         Wrong in what was expected: a word does not take fewer boxes than a page, with or without a price. The reader gives every chip a point
         of the same length, so a word fills it as much as a page. The number of boxes does not say how much is in a chip.
         With a price, 30 to 40 boxes do no better than 8. What helped was more boxes to choose from: with 8,192, one of them is wet, and not only water.

    python run.py free
    python run.py read FILE...        cuts them up and reads them (minutes). Kept in depth.pt
    python run.py thread
    python run.py twins
    python run.py missing
"""
import ast
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import encoder
from encoder import CARD, FLOORS, bare, chips, load, normalize, points, torch

LETTERS = 6000   # the reader does not hear more than about this much at once
WORDS = 3000     # there are too many words to read them all: this many, by chance
ASKED = 1500     # chips that are asked, on each floor


def read(files):
    rows = []  # material, floor, parent, text
    for file in files:
        material = "code" if file.endswith(".py") else "text"
        start = len(rows)
        rows += [(material, floor, None if parent is None else start + parent, text[:LETTERS]) for floor, parent, text in chips(file)]
    chance = random.Random(0)
    heard = [i for i, r in enumerate(rows) if r[1] < 4]
    for material in FLOORS:
        words = [i for i, r in enumerate(rows) if r[0] == material and r[1] == 4]
        heard += chance.sample(words, min(WORDS, len(words)))
    print(f"{len(files)=} {len(rows)=} {len(heard)=}", flush=True)
    once = sorted({rows[i][3] for i in heard}, key=len)
    at = {t: i for i, t in enumerate(once)}
    x = points(once).half().cpu()

    twins = []
    for file in files:
        if file.endswith(".py"):
            for node in ast.walk(ast.parse(Path(file).read_text(encoding="utf-8", errors="replace"))):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and ast.get_docstring(node):
                    says = ast.get_docstring(node).split("\n\n")[0].replace("\n", " ")
                    if len(says) > 25 and len(node.body) > 2:
                        twins.append((says[:400], *(t[:LETTERS] for t in dressed(node))))
    print(f"{len(twins)=}", flush=True)
    kept = {"rows": rows, "heard": heard, "place": [at[rows[i][3]] for i in heard], "x": x, "twins": twins, "twin_x": [points(list(side)).half().cpu() for side in zip(*twins)]}
    torch.save(kept, HERE / "depth.pt")


def dressed(node):
    """The same function three times: as it is, without its own name, and with every name and every text scrambled."""
    code = bare(node)
    yield code
    yield code.replace(node.name, "f")
    names = {}
    tree = ast.parse(code)
    for n in ast.walk(tree):
        for field in "id", "attr", "arg", "name", "asname", "module":
            old = getattr(n, field, None)
            if isinstance(old, str):
                setattr(n, field, names.setdefault(old, f"v{len(names)}"))
        if isinstance(n, ast.Constant) and isinstance(n.value, (str, bytes)):
            n.value = "s" if isinstance(n.value, str) else b"s"
        if isinstance(n, (ast.Global, ast.Nonlocal)):
            n.names = [names.setdefault(o, f"v{len(names)}") for o in n.names]
    yield ast.unparse(tree)


def off(x):
    """What all chips of one floor have in common is taken off."""
    x = x.to(CARD).float()
    return normalize(x - x.mean(0))


def found(asked, among, right):
    """Is the right one the closest, and is it in the first three?"""
    order = (asked @ among.T).topk(min(3, len(among)), 1).indices
    hit = order == right[:, None]
    return 100 * hit[:, 0].float().mean().item(), 100 * hit.any(1).float().mean().item()


def thread(kept, boxes):
    rows, heard = kept["rows"], kept["heard"]
    place = dict(zip(heard, kept["place"]))
    for material, floors in FLOORS.items():
        mine = {f: [i for i in heard if rows[i][0] == material and rows[i][1] == f] for f in range(5)}
        x = {f: off(kept["x"][[place[i] for i in m]]) for f, m in mine.items() if len(m) > 1}
        print(f"\n{material}: from a chip back to what it was cut from. First / in the first three, in %")
        for big in range(4):
            for small in range(big + 1, 5):
                if big not in x or small not in x:
                    continue
                seat = {i: n for n, i in enumerate(mine[big])}
                pairs = []
                for n, i in enumerate(mine[small]):
                    up = rows[i][2]
                    while up is not None and rows[up][1] > big:
                        up = rows[up][2]
                    if up is not None and rows[up][1] == big and up in seat and rows[up][3] != rows[i][3]:
                        pairs.append((n, seat[up]))
                pairs = random.Random(0).sample(pairs, min(ASKED, len(pairs)))
                if len(pairs) < 50:
                    continue
                a, b = (torch.tensor(p, device=CARD) for p in zip(*pairs))
                smear = found(x[small][a], x[big], b)
                boxed = found(normalize(boxes(x[small][a])), normalize(boxes(x[big])), b)
                print(f"  {floors[small]:>9} -> {floors[big]:9} of {len(x[big]):5}   smear {smear[0]:3.0f} / {smear[1]:3.0f}   boxes {boxed[0]:3.0f} / {boxed[1]:3.0f}   luck {100 / len(x[big]):.2f}")


def twins(kept, boxes):
    says, *codes = [off(x) for x in kept["twin_x"]]
    right = torch.arange(len(says), device=CARD)
    print(f"{len(says)} functions, and the sentence that explains each of them. Luck: {100 / len(says):.2f}%")
    for title, code in zip(("the code as it is", "without its own name", "every name and text scrambled"), codes):
        smear, boxed = found(says, code, right), found(normalize(boxes(says)), normalize(boxes(code)), right)
        print(f"  {title:32} smear {smear[0]:3.0f} / {smear[1]:3.0f}   boxes {boxed[0]:3.0f} / {boxed[1]:3.0f}")


def missing(kept, boxes):
    rows, heard = kept["rows"], kept["heard"]
    place = dict(zip(heard, kept["place"]))
    for material, floors in FLOORS.items():
        for f, floor in enumerate(floors):
            m = [i for i in heard if rows[i][0] == material and rows[i][1] == f]
            if len(m) > 20:
                x = off(kept["x"][[place[i] for i in m[:20000]]])
                print(f"  {material} {floor:10} {len(m):6} chips   missing {(x - boxes(x) @ boxes.out).square().sum(1).mean().item():.2f}")


LONGER = (  # each one is the one before, with something more
    ("I took the pan.", "I took the hot pan.", "I took the hot pan with a towel.", "I took the hot pan with a wet towel."),
    ("A dog ran.", "A black dog ran.", "A black dog ran across the street.", "A black dog ran across the street in the rain."),
    ("She read a book.", "She read an old book.", "She read an old book to the children.", "She read an old book to the children in the garden."),
    ("He drove to work.", "He drove to work in the snow.", "He drove to work in the snow without a coat.", "Yesterday he drove to work in the snow without a coat."),
    ("We ate cake.", "We ate chocolate cake.", "We ate chocolate cake at the beach.", "We ate chocolate cake at the beach with our friends."),
)


def usual_from_home(x):
    return normalize(x - torch.load(HERE.parent / "boxes.pt", map_location=CARD)["usual"])


def told(title, x, boxes):
    much = boxes(x)
    many = (much > 0).sum(1).float()
    few, half, lot = many.quantile(torch.tensor([0.1, 0.5, 0.9], device=CARD)).tolist()
    print(f"  {title:18} missing {(x - much @ boxes.out).square().sum(1).mean().item():.2f}   boxes: {half:.0f}, mostly {few:.0f} to {lot:.0f}")


def free(kept, _):
    raised(kept, _, ((2048, None, 0), (2048, None, 0.05), (2048, None, 0.15)))


def stock(kept):
    """What the boxes are raised on, and the chips and sentences that are kept apart."""
    rows, heard = kept["rows"], kept["heard"]
    floor = {}
    for i, p in zip(heard, kept["place"]):
        floor.setdefault(p, rows[i][:2])
    groups = {}
    for p, g in floor.items():
        groups.setdefault(g, []).append(p)
    everyday = load()[2]
    chance = random.Random(0)
    learn, apart = [], {}
    for g, places in groups.items():
        chance.shuffle(places)
        x = off(kept["x"][places])
        tenth = len(x) // 10
        apart[g], rest = x[:tenth], x[tenth:]
        learn.append(rest)
    home = torch.randperm(len(everyday), device=CARD)
    learn = torch.cat([*learn, everyday[home[4000:]]])
    return learn, apart, everyday, home


def raised(kept, _, kinds=((2048, 8, 0), (8192, 16, 0))):
    learn, apart, everyday, home = stock(kept)
    print(f"{len(learn)=}")
    longer = usual_from_home(points([t for one in LONGER for t in one])).reshape(len(LONGER), 4, -1)
    for many, few, price in kinds:
        encoder.BOXES, encoder.KEPT, encoder.PRICE = many, few, price
        torch.manual_seed(0)
        with torch.enable_grad():
            boxes = encoder.Boxes(learn)
            boxes.learn(learn)
        print(f"\n=== {many} boxes, {few or 'no limit'} for each chip, price {price}. Missing, on chips that they never met, and how many boxes they take:")
        for (material, f), x in sorted(apart.items()):
            if len(x) > 20:
                told(f"{material} {FLOORS[material][f]}", x, boxes)
        told("everyday sentence", everyday[home[:4000]], boxes)
        inside = boxes(longer.reshape(20, -1)).reshape(len(LONGER), 4, -1) > 0
        old, gone = inside[:, :3], inside[:, :3] & ~inside[:, 1:]
        print(f"  something is added 15 times: {100 - 100 * gone.sum().item() / old.sum().item():.0f}% of the old boxes are still there. All of them: {(~gone.any(2)).sum().item()} of 15. Boxes for the four lengths: {[round(n, 1) for n in inside.sum(2).float().mean(0).tolist()]}")
        twins(kept, boxes)
        torch.save({"boxes": boxes.state_dict(), "many": many, "few": few}, HERE / f"raised_{many}_{few or 'free'}_{price}.pt")


if __name__ == "__main__":
    what, *files = sys.argv[1:]
    if what == "read":
        read(files)
        sys.exit()
    kept = torch.load(HERE / "depth.pt")
    with torch.no_grad():
        {"thread": thread, "twins": twins, "missing": missing, "raised": raised, "free": free}[what](kept, load()[0])
