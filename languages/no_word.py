"""
BOXES WITHOUT A WORD

What:    The boxes of run.py, raised on six languages. Two rules choose the boxes, and nobody picks them by hand.
         together  Another model, multilingual MiniLM, finds the box again: from its 10 strongest English sentences to its 10 strongest in each of the
                   five other languages, and the right box is among the 3 closest of all boxes, every time.
         no word   Of its 20 strongest sentences, no word is in more than 3, in English and also in French. Endings are cut off, and words that are
                   in more than 2 of 100 sentences of the language do not count.
         They are written to no_word.md, in English and French only, in the order of how near the sentences are to each other.

Why:     It is easy to see the boxes that have a word, such as hospital, because one can name them. The others may hold something that has no word.

Expect:  (Claude, 31 December 2026, before it was run) 30 to 80 boxes. In half of them one can feel what it is, and a whole phrase is needed to say it.
Result:  39 boxes, of 942 that belong together in all six languages and 1,081 that have 20 sentences or more in each. Some are only a form of speech:
         a question, an exclamation, Tom who is called. Others hold something: to do one thing so that another one happens (804), what was held and
         is let go (472), to come back to oneself (1861), not going to last (1743), to hold on (549). These words are Claude's, and not the machine's.

    python no_word.py          after run.py
"""
import re
from collections import Counter
from run import *   # run.py of this directory
from sentence_transformers import SentenceTransformer


def stems(text):
    return {w[:5] for w in re.findall(r"[^\W\d_]+", text.lower()) if len(w) > 1}


if __name__ == "__main__":
    with torch.no_grad():
        *_, said, place, _ = read_all()
        kept = torch.load(HERE / "six.pt", map_location=CARD)
        encoder.BOXES, encoder.KEPT = 2048, 8
        boxes = Boxes(torch.randn(2048, 1024, device=CARD))
        boxes.load_state_dict(kept["boxes"])
        much = {l: torch.cat([boxes(p) for p in v.split(4096)]) for l, v in place.items()}
        alive = (torch.stack([(m > 0).sum(0) for m in much.values()]) >= 20).all(0)

        judge = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device=CARD)
        seen = {l: judge.encode(s, convert_to_tensor=True, normalize_embeddings=True, batch_size=256) for l, s in said.items()}
        seen = {l: normalize(v - v.mean(0)) for l, v in seen.items()}
        top = {l: normalize(seen[l][m.topk(10, 0).indices].mean(0)) for l, m in much.items()}
        together = alive.clone()
        for l in list(LANGUAGES)[1:]:
            s = top["eng"] @ top[l].T
            s[:, ~alive] = -9
            together &= (s.topk(3, 1).indices == torch.arange(2048, device=CARD)[:, None]).any(1)
        near = torch.stack([(top["eng"] * top[l]).sum(1) for l in list(LANGUAGES)[1:]]).min(0).values
        print(f"{alive.sum()=} {together.sum()=}")

        often = {l: Counter(w for t in said[l] for w in stems(t)) for l in ("eng", "fra")}
        chosen = []
        for b in together.nonzero().flatten().tolist():
            share = 0
            for l in "eng", "fra":
                words = Counter(w for i in much[l][:, b].topk(20).indices.tolist() for w in stems(said[l][i]) if often[l][w] < 0.02 * MANY)
                share = max(share, words.most_common(1)[0][1] if words else 0)
            if share <= 3:
                chosen.append(b)
        chosen.sort(key=lambda b: -near[b])
        print(f"{len(chosen)=}")
        out = ["# Boxes without a word", "", f"{len(chosen)} boxes. In each of them the sentences belong together in six languages, by the judgement of another model, and no word keeps coming back. Only English and French are shown. Nobody gave them a name.", "", "The sentences are from [Tatoeba](https://tatoeba.org), under [CC BY 2.0 FR](https://creativecommons.org/licenses/by/2.0/fr/).", ""]
        for b in chosen:
            out += [f"## {b}", ""]
            for l, many in ("eng", 7), ("fra", 5):
                once = list(dict.fromkeys(said[l][i] for i in much[l][:, b].topk(many + 4).indices.tolist()))[:many]
                out += [f"- {t}" for t in once] + [""]
        (HERE / "no_word.md").write_text("\n".join(out), encoding="utf-8")
