"""
IS IT THE BOXES, OR WOULD ANYTHING DO THAT?

What:    The same questions as in run.py, and the same sentences, for boxes that learned nothing.
         raised    The boxes of run.py, raised three times from other random sentences.
         sentences The boxes before they are raised: each one is a random sentence.
         random    Each box is a random direction.
         all       How many boxes have 5 sentences or more in each of the six languages?
         even      How evenly are the sentences of a box spread over the six languages? 1 is completely even.
         same      Of the 8 boxes of a sentence, how many does its translation have? 1,000 pairs for each of five languages. Also for wrong pairs.
         found     With only which boxes: is the translation the closest of 1,000?
         judge     Another model that had no part in this, multilingual MiniLM. It gets the 5 strongest English sentences of a box, and the 5 strongest of
                   the same box in another language. Among all boxes, is the right one the closest? So: is a box about the same thing in both?
         again     How many boxes come back with more than half of the same sentences, when they are raised again?

Why:     In run.py, 1,761 of 2,048 boxes had all six languages. With 15,000 sentences in each language and 8 boxes for each, a box gets 59 sentences of a
         language on average. So that number could mean nothing. And that the 30 open boxes are about one thing was only judged by Claude.

Expect:  (Claude, 31 December 2026, before it was run)
         all       raised 86%, sentences 85%, random 60%. So this number does not show much.
         even      raised 0.95, sentences 0.95, random 0.85.
         same      raised 3.8, sentences 3.3, random 2.0 of 8.
         found     raised 85%, sentences 80%, random 60%.
         judge     raised 75%, sentences 65%, random 25%. By chance: 0.05%.
         again     33%.
Result:            all    even   same   wrong pairs   found   judge        again
         raised    86%    0.95   3.8    0.07          82%     71, 72, 72%  34 to 35%
         sentences 98%    0.95   4.1    0.04          73%     67, 67, 68%
         random    100%   0.98   1.9    0.04          47%     12, 13, 12%
         The place itself, without boxes, finds the translation in 96 to 97%.
         So that all six languages are in a box shows nothing. That a box is about the same thing in them does, by another model: 72% and 12%.
         Most of it is there before the boxes are raised: a random sentence as a box gets 67%. Raising them helps more to find the translation.
         The judge, multilingual MiniLM, was taught with translations, and some of them came from Tatoeba. It is the same judge for all three.

    python controls.py          after run.py
"""
from run import *   # run.py of this directory
from sentence_transformers import SentenceTransformer

SEEDS = 3


def made(seed, how, x):
    encoder.BOXES, encoder.KEPT = 2048, 8
    torch.manual_seed(seed)
    boxes = Boxes(x)
    if how == "random":
        boxes.out.data = normalize(torch.randn_like(boxes.out))
        boxes.into.data = boxes.out.data.clone()
    if how == "raised":
        with torch.enable_grad():
            boxes.learn(x)
    return boxes


if __name__ == "__main__":
    with torch.no_grad():
        _, english, text, pairs, said, place, usual = read_all()
        x = torch.cat(list(place.values()))
        judge = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2", device=CARD)
        seen = {l: judge.encode(s, convert_to_tensor=True, normalize_embeddings=True, batch_size=256) for l, s in said.items()}
        seen = {l: normalize(v - v.mean(0)) for l, v in seen.items()}
        a = {l: normalize(points([english[i] for i, _ in p]) - usual["eng"]) for l, p in pairs.items()}
        b = {l: normalize(points([text[l][j] for _, j in p]) - usual[l]) for l, p in pairs.items()}
        mean = lambda v: sum(v) / len(v)
        first = lambda s: 100 * (s.argmax(1) == torch.arange(len(s), device=CARD)).float().mean().item()
        print("the place itself, without boxes: the translation is found in", {l: f"{first(a[l] @ b[l].T):.0f}%" for l in pairs})
        before = []
        for how, seeds in ("raised", SEEDS), ("sentences", SEEDS), ("random", SEEDS):
            for seed in range(seeds):
                boxes = made(seed, how, x)
                much = {l: torch.cat([boxes(p) for p in v.split(4096)]) for l, v in place.items()}
                count = torch.stack([(m > 0).sum(0) for m in much.values()]).float()
                alive = (count >= 5).all(0)
                share = count[:, alive] / count[:, alive].sum(0)
                even = -(share * share.clamp(min=1e-9).log()).sum(0).mean().item() / torch.tensor(6.).log().item()
                one, two = ({l: (boxes(v[l]) > 0).float() for l in pairs} for v in (a, b))
                same = mean([(one[l] * two[l]).sum(1).mean().item() for l in pairs])
                wrong = mean([(one[l] * two[l].roll(1, 0)).sum(1).mean().item() for l in pairs])
                found = mean([first(one[l] @ two[l].T + 1e-4 * torch.rand(len(one[l]), len(one[l]), device=CARD)) for l in pairs])
                top = {l: normalize(seen[l][much[l][:, alive].topk(5, 0).indices].mean(0)) for l in place}
                agree = {l: first(top["eng"] @ top[l].T) for l in pairs}
                line = f"CONTROL {how:10} {seed}: all {100 * alive.float().mean():3.0f}%   even {even:.2f}   same {same:.2f}, wrong pairs {wrong:.2f}   found {found:3.0f}%   judge {mean(list(agree.values())):3.0f}% {({l: round(v) for l, v in agree.items()})}"
                if how == "raised":
                    on = (torch.cat(list(much.values())) > 0).float()
                    for other in before:
                        both = on.T @ other
                        best = (both / (on.sum(0)[:, None] + other.sum(0) - both).clamp(min=1)).max(1).values
                        line += f"   again {100 * (best[on.sum(0) >= 10] > 0.5).float().mean():.0f}%"
                    before.append(on)
                print(line, flush=True)
