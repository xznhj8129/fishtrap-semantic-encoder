"""
WHO, AND WHAT HAPPENED. CAN GUY LEARN FROM SOMEBODY ELSE'S OUCH?

What:    1. split. The same sentence with I, he, she, you, we and they: what changes between them on the map is who. That part is cut off and kept apart,
            and what is left is what happened. It learns this from English only.
            same      Of the 8 boxes of a sentence with I, how many are there with he? Before, and after who is taken off.
            who       Is it found out who it is, from the part that was cut off? Of six. New English sentences, and the translations by people of
                      sentences with I, he and she in French, German, Spanish, Latin, Russian and Mandarin. In Spanish, Latin and Russian, who can be in the
                      verb only. In Latin and Spanish the verb does not say whether it is he or she.
            language  Does a translation have more of the same boxes when who is off?
         2. Guy, the simulated man of the companion work, remembers with its engine. He is told 24 stories that went wrong and 24 that went well, all about somebody else (stories.tsv). "He burned his hand on the hot pan",
            "He washed the cold pan". Each is one episode: who, the boxes, and bad or not. Then he is in front of something himself: "I am going to pick
            up the hot pan", and "... the cold pan". The engine is asked what that brings to mind (compare, 4.3).
            expects   What all of it agrees on. Is bad in there?
            fears     Has bad always followed on some part of it (5.7)?
            right     Does the one story that is about this come to mind?
            With who in the boxes, with who apart (kept with the story, and not asked for: which index it is does not matter, 2.2), with plain words instead of boxes, and with the nearest place without any engine.
            The stories are told in English, in Russian and in Mandarin. What is in front of him is always in English.
         3. flinch. Nobody tells him that it was bad. He only knows 16 times that he was hurt himself and 16 times that he was not, about other
            things. Does a story make him flinch? Then 2 again, with only what he felt himself.

Why:     In the sheet, 2.2: xy(i' + i). "What happened to one observer can therefore be expected for another." And the outcome is his own: a signal that
         a story causes in him is recorded without brackets. Who should be the index (1.4), and not one of the 8 boxes (levels/somebody.py).
         The stories were written by Claude, and that is a weakness. The pairs differ in one thing, so the pan alone does not help him.

Expect:  (Claude, 31 December 2026, before it was run)
         same      5 of 8 before, and 7 after.
         who       English 95%, French 85%, Russian 80%, Mandarin 85%. Russian with the person only in the verb: 65%. A guess: 17%.
                   (Added before any result, with three more languages) German 90%, Spanish 75%, Latin 60%. When nobody said who, he
                   and she are not known in Latin and Spanish, and it says he. But it knows that it is not me in 80%.
         language  a little more, by 5 of 100.
         Guy       expects, in front of the danger / in front of the harmless one: with who in the boxes 35 / 15, who apart 45 / 10, words 45 / 15.
                   The nearest place: 90 / 15. right: 60% before, 70% after. Russian and Mandarin: 10 less than English, and words 0.
         flinch    75% of the bad stories, and 20% of the others. The whole chain: 30 / 10.
Result:  1. same      5.2 of 8 before, and 6.5 after. With another sentence 0.1 and 0.2.
            who       English 95 to 100%. Right for I / he / she: French 93 / 70 / 98, German 92 / 65 / 57, Spanish 70 / 69 / 77, Russian 86 / 95 / 93,
                      Mandarin 78 / 90 / 93. Latin 36 / 27 / 33: the reader does not know Latin, a translation has 1 box of 8 in common.
                      When nobody said who, in Spanish: I 70%, and he or she is not taken for I in 96%.
            language  A little less, and not more: who was one of the things that they had in common.
         2. Guy       in front of the danger / of the harmless one, 24 each
                                        expects bad     fears bad      the right story comes to mind
            English   words             71 / 0          96 / 8         96%      they have the same words in them, such as hot pan
                      8 boxes           25 / 0          92 / 33        98%
                      8, who apart      12 / 0          83 / 25        96%
                      nearest place     88 / 0                         94%
            Russian   words             0               0              0
                      8 boxes           12 / 0          75 / 38        94%
                      8, who apart      17 / 4          88 / 54        96%
                      nearest place     75 / 12                        79%
            Mandarin  words             0               0              0
                      8 boxes           4 / 0           79 / 29        79%
                      8, who apart      8 / 0           92 / 33        83%
                      nearest place     67 / 0                         81%
            How many of the 48 stories come to mind: 2.9 in English, 4.1 in Russian and 3.9 in Mandarin, with 8 boxes. By chance, 4 have the right one
            in 8%. With words: 1.5, and 0 in the two others.
            He hears "He burned his hand on the hot pan" in three languages, and in front of the hot pan it comes back by the same three boxes each
            time, when who is apart: hot, fire and cooking. With who in the boxes, it does not come back in Mandarin: there it is the cold pan. With 8 boxes he fears most dangers, and also a quarter to a half of the harmless things. One box in common
            brings back a story. That is not a fault, it is recall (2.2). The cold pan brings back the icy
            stairs and the thin ice, by box 702, and that box is cold. After one bad time, everything in it explains it equally well (2.5), so he has
            to try before he can know that it is hot, and not the pan. He has not tried anything here.
            Some links are only the word: the cold pan is also in the box of having a cold, and in one for words with pan, such as pantry.
            Taking who out of the boxes did not help him: better in Mandarin and Russian for the dangers, and worse for the harmless ones in Russian.
         3. flinch    Much better than expected. After 16 times that he was hurt himself, about other things, he flinches at 88 to 100% of the bad
                      stories, and at 0 to 12% of the good ones, in all three languages. This is with the place, and a step from fine to hurt.
                      With the engine and 16 boxes: 33 to 58%, and 4 to 12%.
                      What he fears with only his own flinch is the same as when he is told that it was bad.
         Wrong at first: who was also asked for, and in Mandarin he then remembered stories because both were about me.

    python run.py
"""
import bz2
import json
import random
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import encoder
from encoder import CARD, Boxes, normalize, points, torch

ENGINE = HERE.parents[1] / "semantic-associative-agency/lean/.lake/build/bin/association"
PEOPLE = {"I": ("I", "me", "my", "mine", "myself"), "he": ("He", "him", "his", "his", "himself"), "she": ("She", "her", "her", "hers", "herself"),
          "you": ("You", "you", "your", "yours", "yourself"), "we": ("We", "us", "our", "ours", "ourselves"), "they": ("They", "them", "their", "theirs", "themselves")}
SAME_VERB = r"I (had|could|couldn't|can|can't|didn't|did|would|wouldn't|will|won't|should|must|might|never|lost|went|saw|got|found|took|made|came|ate|felt|thought|said|told|gave|left|bought|knew|heard|met|wanted|tried|used)\b"
SPOKEN = {"rus": "я|меня|мне|мной|мой|моя|моё|мои|он|его|ему|им|нём|она|её|ей|ней",   # words that say who. Without them, it is only in the verb
          "spa": "yo|me|mí|mi|mis|él|ella|su|sus|le|lo|la|se", "lat": "ego|me|mihi|meus|mea|meum|meam|is|ea|ille|illa|eum|eam|ei|eius|suus|sua|suum|suam|se|sibi"}
WHO = 8   # directions on the map that are about who
HURT = """I hit my thumb with the hammer.|I twisted my ankle on the football field.|I bumped my head on the low door.|My tooth hurt so much that I could not sleep.|I caught my finger in the car door.|I scraped my knee when I fell off my bike.|I had a bad headache all day.|The barber cut my ear.|I got soap in my eyes.|I stepped on a sharp stone.|I threw up after the boat ride.|A boy punched me in the face.|I got a splinter in my palm.|My back hurt after I carried the boxes.|I was so cold that my toes hurt.|I swallowed something very bitter and coughed for an hour.""".split("|")
FINE = """I took a warm bath.|I ate an apple.|I read a book on the sofa.|I slept well all night.|I sat in the garden with a cup of tea.|I listened to music.|I washed the dishes.|I put on a warm sweater.|I walked to the shop and bought bread.|I played cards with my friends.|I opened the window to let in fresh air.|I wrote a letter to my mother.|I watered the plants.|I ate a piece of cake.|I sat by the fireplace.|I cleaned my shoes.""".split("|")


def told_by(text, person):
    names = dict(zip(PEOPLE["I"], PEOPLE[person]))
    return re.sub(r"[A-Za-z]+(?:'[a-z]+)?", lambda m: names.get(m[0], m[0]), text)


def read_tatoeba(language, wanted):
    """Sentences of this language that are translations of an English one with I, he or she."""
    chance, out = random.Random(0), {p: [] for p in wanted}
    for a, b in LINKS[language]:
        if a in ENGLISH:
            out[ENGLISH[a][0]].append((ENGLISH[a][1], b))
    need = {b for v in out.values() for _, b in v}
    text = {}
    for line in bz2.open(HERE.parent / f"data/tat/{language}.bz2", "rt", encoding="utf-8"):
        number, _, said = line.rstrip("\n").split("\t")
        if int(number) in need:
            text[int(number)] = said
    for p in out:
        pairs = [(a, text[b]) for a, b in out[p] if b in text]
        out[p] = chance.sample(pairs, min(400, len(pairs)))
    return out


def raise_on(x, many, few):
    encoder.BOXES, encoder.KEPT = many, few
    torch.manual_seed(0)
    boxes = Boxes(x)
    with torch.enable_grad():
        boxes.learn(x)
    return boxes


def lit(boxes, x, few):
    encoder.KEPT = few
    return [[f"box {b}" for b in row.nonzero().flatten().tolist()] for row in boxes(x)]


def ask(episodes, nows):
    """The engine: what does each of these bring to mind?"""
    lines = [{"outcomes": ["bad"]}, *({"remember": e} for e in episodes), *({"compare": q} for q in nows)]
    out = subprocess.run([ENGINE], input="".join(json.dumps(x) + "\n" for x in lines), capture_output=True, text=True, check=True).stdout.splitlines()
    return [json.loads(x) for x in out[-len(nows):]]


def guy(title, stories, outcomes, nows):
    """stories: marks of the 24 bad ones and then of the 24 good ones. nows: in front of the 24 dangers, and then of the 24 harmless things."""
    answers = ask([marks + [o] for marks, o in zip(stories, outcomes)], nows)
    half = len(nows) // 2
    expects = [("bad" in a["expect"]) for a in answers]
    fears = [any("bad" in b["always"] for b in a["because"]) for a in answers]
    right = [any(i + 1 in b["episodes"] for b in a["because"]) for i, a in enumerate(answers)]
    many = sum(len({e for b in a["because"] for e in b["episodes"]}) for a in answers) / len(answers)   # how many stories come to mind
    share = lambda v: f"{100 * sum(v[:half]) / half:3.0f} / {100 * sum(v[half:]) / half:3.0f}"
    if title.startswith("8 boxes"):
        for i in 0, half:   # the hot pan, and the cold one
            print(f"    in front of the {'hot' if i == 0 else 'cold'} pan:", "; ".join(f"story {b['episodes']} by {b['part']}{' BAD' if 'bad' in b['always'] else ''}" for b in answers[i]["because"]))
    print(f"GUY {title:46} expects {share(expects)}   fears {share(fears)}   the right story {100 * sum(right) / len(right):3.0f}%, of {many:.1f} that come to mind", flush=True)


if __name__ == "__main__":
    with torch.no_grad():
        home = torch.load(HERE.parent / "boxes.pt", map_location=CARD)
        x, usual = home["x"], home["usual"]
        said = [line.split("\t")[1] for line in (HERE.parent / "sentences/sentences.tsv").read_text(encoding="utf-8").split("\n") if line]
        place = lambda texts: normalize(points(texts) - usual)

        print("1. split")
        own = [t for t in said if re.match(SAME_VERB, t) and not re.search(r"\b(he|him|his|she|her|you|your|we|us|our|they|them|their|am|I'm|I've|I'd|I'll)\b", t[1:])]
        six = torch.stack([place([told_by(t, p) for t in own]) for p in PEOPLE], 1)
        learn, new = six[300:], six[:300]
        apart = learn - learn.mean(1, keepdim=True)   # what both have is taken off. What is left is who
        who = torch.linalg.svd(apart.reshape(-1, 1024), full_matrices=False).Vh[:WHO]
        persons = normalize((apart.mean(0)) @ who.T)
        cut = lambda v: normalize(v - v @ who.T @ who)
        find = lambda v: (normalize((v - middle) @ who.T) @ persons.T).argmax(1)
        middle = learn.mean((0, 1))
        everyday = raise_on(x, 2048, 8), raise_on(x, 8192, 16)
        rest = raise_on(cut(x), 2048, 8), raise_on(cut(x), 8192, 16)
        print(f"   {len(own)=}   who is {100 * (x @ who.T).square().sum(1).mean():.1f}% of a place on the map")
        for name, boxes, see in ("before", everyday[0], lambda v: v), ("after", rest[0], cut):
            encoder.KEPT = 8
            i, he = (boxes(see(new[:, n])) > 0 for n in (0, 1))
            far = boxes(see(new[:, 1].roll(1, 0))) > 0
            print(f"   same, {name}: {(i & he).sum(1).float().mean():.1f} of 8, with another sentence {(i & far).sum(1).float().mean():.1f}")
        names = list(PEOPLE)
        guess = find(new.reshape(-1, 1024)).reshape(300, 6)
        print("   who, new English sentences:", {p: f"{100 * (guess[:, n] == n).float().mean():.0f}%" for n, p in enumerate(names)})

        ENGLISH = {}
        for line in bz2.open(HERE.parent / "data/tat/eng.bz2", "rt", encoding="utf-8"):
            number, _, t = line.rstrip("\n").split("\t")
            m = re.match(r"(I|He|She) ", t)
            if m and len(t) < 90 and len(re.findall(r"\b(I|me|my|he|him|his|she|her|you|your|we|us|our|they|them|their|Tom|Mary)\b", t, re.I)) == 1:
                ENGLISH[int(number)] = {"I": "I", "He": "he", "She": "she"}[m[1]], t
        LINKS = {l: [tuple(map(int, line.split("\t"))) for line in bz2.open(HERE.parent / f"data/tat/eng-{l}_links.tsv.bz2", "rt")] for l in ("fra", "deu", "spa", "lat", "rus", "cmn")}
        for language in LINKS:
            by = read_tatoeba(language, ("I", "he", "she"))
            texts = [b for p in by for _, b in by[p]]
            right = torch.tensor([names.index(p) for p in by for _ in by[p]], device=CARD)
            v = points(texts)
            v = normalize(v - v.mean(0))   # how this language always sounds
            hit = find(v + middle) == right
            line = {p: f"{100 * hit[right == names.index(p)].float().mean():.0f}%" for p in by}
            if language in SPOKEN:
                silent = torch.tensor([not re.search(rf"\b({SPOKEN[language]})\b", t, re.I) for t in texts], device=CARD)
                line["nobody said who"] = {p: f"{100 * hit[silent & (right == names.index(p))].float().mean():.0f}% of {(silent & (right == names.index(p))).sum()}" for p in by}
                line["not me, when it is he or she"] = f"{100 * (find(v + middle)[silent & (right != 0)] != 0).float().mean():.0f}%"
            english = place([a for p in by for a, _ in by[p]])
            share = []
            for boxes, see in (everyday[0], lambda q: q), (rest[0], cut):
                encoder.KEPT = 8
                a, b = boxes(see(english)) > 0, boxes(see(v)) > 0
                share.append(f"{(a & b).sum(1).float().mean():.2f}")
            print(f"   who, {language}, {len(texts)} sentences: {line}   the same boxes as in English, before and after: {share}", flush=True)

        print("\n2. Guy. In %: in front of the danger / of the harmless one")
        rows = [line.split("\t") for line in (HERE / "stories.tsv").read_text(encoding="utf-8").split("\n") if line]
        column = lambda *c: [r[n] for n in c for r in rows]
        now = column(2, 3)
        tell = {"English": column(0, 1), "Russian": column(4, 5), "Mandarin": column(6, 7)}
        told = ["bad"] * len(rows) + ["-bad"] * len(rows)
        often = Counter(w for t in said for w in set(re.findall(r"[a-z]+", t.lower())))
        plain = lambda texts: [sorted(w for w in set(re.findall(r"\w+", t.lower())) if often[w] < 0.02 * len(said)) for t in texts]
        me = [names[n] for n in find(place(now)).tolist()]
        print("   in front of him, who is it?", Counter(me))
        alien = {"English": usual}
        for language in "Russian", "Mandarin":   # how the language always sounds, from its sentences of Tatoeba and not from the stories
            code = {"Russian": "rus", "Mandarin": "cmn"}[language]
            alien[language] = points([b for v in read_tatoeba(code, ("I", "he", "she")).values() for _, b in v]).mean(0)
        flinched = {}
        for language, texts in tell.items():
            v, q = normalize(points(texts) - alien[language]), place(now)
            print(f"-- told in {language}")
            guy("plain words", plain(texts), told, plain(now))
            persons_told = [f"who {names[n]}" for n in find(v).tolist()]
            print("    who is it about?", Counter(persons_told).most_common(4))
            for few, n in (8, 0), (16, 1):
                guy(f"{few} boxes, who is in them", lit(everyday[n], v, few), told, lit(everyday[n], q, few))
                marks, mine = lit(rest[n], cut(v), few), lit(rest[n], cut(q), few)
                guy(f"{few} boxes, and who apart", [m + [w] for m, w in zip(marks, persons_told)], told, mine)
            for title, see in ("the nearest place, no engine", lambda p: p), ("the nearest place, without who", cut):
                near = (see(q) @ see(v).T).argmax(1).tolist()
                bad = [told[j] == "bad" for j in near]
                h = len(rows)
                print(f"GUY {title:46} expects {100 * sum(bad[:h]) / h:3.0f} / {100 * sum(bad[h:]) / h:3.0f}                       the right story {100 * sum(i == j for i, j in enumerate(near)) / len(near):3.0f}%")

            # 3. nobody tells him that it was bad
            life = place(HURT + FINE)
            felt = ["bad"] * len(HURT) + ["-bad"] * len(FINE)
            for title, see in ("with who", lambda p: p), ("who apart", cut):
                a, b, s = see(life[:len(HURT)]).mean(0), see(life[len(HURT):]).mean(0), see(v)
                flinch = (s @ normalize(a - b, dim=0) > ((see(life) @ normalize(a - b, dim=0)).mean())).tolist()
                print(f"    flinches, {title}: {100 * sum(flinch[:h]) / h:.0f}% of the bad stories, {100 * sum(flinch[h:]) / h:.0f}% of the good ones")
            marks, mine = lit(rest[1], cut(v), 16), lit(rest[1], cut(q), 16)
            answers = ask([m + [o] for m, o in zip(lit(rest[1], cut(life), 16), felt)], marks)
            fear = ["bad" in a["expect"] for a in answers]
            print(f"    the same with the engine and 16 boxes, expects bad: {100 * sum(fear[:h]) / h:.0f}% of the bad stories, {100 * sum(fear[h:]) / h:.0f}% of the good ones")
            guy("16 boxes, who apart, and only his own flinch", [m + [w] for m, w in zip(marks, persons_told)], ["bad" if f else "-bad" for f in flinch], mine)
