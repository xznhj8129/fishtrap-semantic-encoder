"""
DOES A PICTURE LIGHT UP THE SAME BOXES AS A SENTENCE?

What:    The same cutter, with a reader that puts sentences and pictures on one map: Qwen3-VL-Embedding-2B. New boxes are raised on 36,000 everyday
         sentences in six languages, and on no picture at all. Then 2,000 photos of COCO go through them, and the captions that people wrote for them.
         Pictures are handled as one more language: what all pictures have in common is taken off.
         same      Of the 8 boxes of a photo, how many does its caption have? And two captions of one photo, by two people? And a wrong caption?
         found     With only which boxes: is the right caption the closest of 2,000?
         Controls  Boxes in random directions, and boxes that are random sentences and were not raised.
         open      The boxes with the strongest sentences and the strongest photos next to each other, in data/pictures.jpg. Only boxes that are
                   strong in both, and of these 14 by chance. And the box of not yet.
         dark      Which boxes does no photo light up, although they have 10 sentences or more in each of the six languages? 20 of them by chance. And how
                   many of these does no caption light up either? A caption only says what is in the photo, so that is the control.

Why:     A word is only a projection of what it stands for (the sheet, 5.8). Six languages are still all language. A picture is not. If a photo lights
         up a box that was raised on sentences only, then the box is not about words.
         But an empty chair before a friend comes and after the friend has left is the same photo. Not yet and no longer are not in the picture. They
         are in somebody who remembers and waits (the sheet, 4.7, what is held in mind). So some boxes should stay dark for a camera.

Expect:  (Claude, 31 December 2026, before it was run)
         same      photo and caption 3.0 of 8, two captions 4.0, wrong 0.1. Random directions: 1.5.
         found     the place 80%, the boxes 45%, sentences as boxes 40%, random directions 15%. By chance 0.05%.
         open      Things, places and actions are right in most of them. Not yet has no good photo.
         dark      300 to 500 boxes. Most are about what somebody wants, thinks, says or expects, and about time. Few are about things.
Result:  same      photo and caption 2.0 of 8, two captions of one photo 2.9, wrong caption 0.14. Random directions: 0.4 and 1.2. Sentences as boxes: as good.
         found     Photo to caption: the place 52%, the boxes 14%, random directions 3%. Two captions: 35%, 20% and 13%. Much lower than expected, but
                   many photos of COCO show the same things, and people describe different parts of them.
         open      Good for things and places: horses, snow, the sea, tennis, cats, pizza, a garden. Bad for numbers, ages and names.
         dark      128 of 752 boxes that are alive in six languages have no photo. Not yet is one of them: 0 photos, and 4 of 4,000 captions. Many of
                   the others are about somebody who wants, knows, asks, worries, thinks or waits, and about time: to have to, to be allowed to,
                   tomorrow, again, for years, what a shame, it depends, already (dark.md). 50 of them have no caption either. Some could have a
                   photo, such as a film or a shirt, so dark also means that 2,000 photos do not show everything.
                   One sentence can have both: "I want all the dogs" is in the box of dogs, with 75 photos, and in the box of I want, with none.

    python run.py read     reads the sentences and the photos, and keeps them in data/pictures.pt
    python run.py
"""
import io
import json
import random
import sys
import time
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "languages")]
import encoder
from encoder import CARD, Boxes, normalize, torch

READER = Path.home() / "AI/MODELS/hf/Qwen3-VL-Embedding-2B"
COCO, KEPT = HERE.parent / "data/coco", HERE.parent / "data/pictures.pt"
MANY, PHOTOS, SIDE, NUMBERS = 6000, 2000, 448, 1024   # NUMBERS: the first 1,024 of 2,048, as many as the other reader has
BEFORE, AFTER = "<|im_start|>system\nRepresent the user's input.<|im_end|>\n<|im_start|>user\n", "<|im_end|>\n<|im_start|>assistant\n"
NOT_YET = ["Not yet.", "Pas encore.", "Noch nicht.", "Aún no.", "Ещё не.", "还没。", "I haven't done it yet.", "Je ne l'ai pas encore fait."]


class Reader:
    def __init__(self):
        from transformers import AutoProcessor, Qwen3VLModel, Qwen3VLForConditionalGeneration
        self.cut = AutoProcessor.from_pretrained(READER)
        whole, report = Qwen3VLForConditionalGeneration.from_pretrained(READER, dtype=torch.float16, output_loading_info=True)
        assert {k for k in report["missing_keys"]} <= {"lm_head.weight"} and not report["unexpected_keys"], report
        self.model = whole.model.to(CARD).eval()
        # torch 2.9 is very slow at the first step of a picture, a convolution that looks at each patch once. That is the same as one multiplication
        step = self.model.visual.patch_embed
        weight, bias = step.proj.weight.flatten(1), step.proj.bias
        step.forward = lambda patches: patches.to(weight.dtype).view(-1, weight.shape[1]) @ weight.T + bias

    def last(self, batch):
        seen = self.model(**batch, use_cache=False).last_hidden_state
        end = batch["attention_mask"].sum(1) - 1
        return normalize(seen[torch.arange(len(end), device=CARD), end][:, :NUMBERS].float())

    def texts(self, texts, room=12000):
        pieces = self.cut.tokenizer([BEFORE + t + AFTER for t in texts], add_special_tokens=False).input_ids
        order, out = sorted(range(len(pieces)), key=lambda i: len(pieces[i])), torch.empty(len(pieces), NUMBERS)
        while order:
            longest = len(pieces[order[-1]])
            some, order = order[-max(1, room // longest):], order[:-max(1, room // longest)]
            ids = torch.tensor([pieces[i] + [0] * (longest - len(pieces[i])) for i in some], device=CARD)
            there = torch.tensor([[1] * len(pieces[i]) + [0] * (longest - len(pieces[i])) for i in some], device=CARD)
            out[some] = self.last({"input_ids": ids, "attention_mask": there}).cpu()
        return out

    def photos(self, photos, at_once=8):
        out = []
        for i in range(0, len(photos), at_once):
            some = photos[i:i + at_once]
            text = [f"{BEFORE}<|vision_start|><|image_pad|><|vision_end|>{AFTER}"] * len(some)
            batch = self.cut(text=text, images=some, return_tensors="pt", padding=True, padding_side="right").to(CARD)
            batch["pixel_values"] = batch["pixel_values"].half()
            out.append(self.last(dict(batch)).cpu())
        return torch.cat(out)


def photo(store, name):
    from PIL import Image
    image = Image.open(io.BytesIO(store.read(f"val2017/{name}"))).convert("RGB")
    image.thumbnail((SIDE, SIDE))
    return image


def read():
    from run import LANGUAGES, read_all   # languages/run.py
    reader, start = Reader(), time.time()
    notes = json.loads(zipfile.ZipFile(COCO / "annotations_trainval2017.zip").read("annotations/captions_val2017.json"))
    says = {}
    for a in notes["annotations"]:
        says.setdefault(a["image_id"], []).append(a["caption"].strip())
    images = random.Random(0).sample(sorted(notes["images"], key=lambda m: m["id"]), PHOTOS)
    names, captions = [m["file_name"] for m in images], [says[m["id"]][:2] for m in images]
    store = zipfile.ZipFile(COCO / "val2017.zip")
    photos = []
    for i in range(0, PHOTOS, 200):
        photos.append(reader.photos([photo(store, n) for n in names[i:i + 200]]))
        print(f"{i + 200} photos, {time.time() - start:.0f} seconds", flush=True)
    kept = {"names": names, "captions": captions, "photos": torch.cat(photos), "says": [reader.texts([c[k] for c in captions]) for k in (0, 1)], "not_yet": reader.texts(NOT_YET)}
    said = {l: s[:MANY] for l, s in read_all()[4].items()}
    kept |= {"said": said, "place": {}}
    for l, s in said.items():
        kept["place"][l] = reader.texts(s)
        print(f"{LANGUAGES[l]}, {time.time() - start:.0f} seconds", flush=True)
        torch.save(kept, KEPT)


def first(a, b):
    s = a @ b.T
    return 100 * (s.argmax(1) == torch.arange(len(s), device=CARD)).float().mean().item()


def sheet(rows, kept, file):
    """Each row is a box: its strongest sentences, and its strongest photos."""
    from PIL import Image, ImageDraw, ImageFont
    import textwrap
    font, bold = (ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf", 15) for b in ("", "-Bold"))
    store, high, wide = zipfile.ZipFile(COCO / "val2017.zip"), 190, 520
    page = Image.new("RGB", (wide + 5 * (high + 8), len(rows) * (high + 14)), "white")
    draw = ImageDraw.Draw(page)
    for r, (box, lines, names) in enumerate(rows):
        y = r * (high + 14) + 6
        draw.text((10, y), f"box {box}", font=bold, fill="black")
        draw.multiline_text((10, y + 22), "\n".join(textwrap.shorten(l, 62, placeholder="...") for l in lines), font=font, fill=(40, 40, 40), spacing=5)
        for c, n in enumerate(names):
            image = photo(store, n)
            side = min(image.size)
            left, top = (image.width - side) // 2, (image.height - side) // 2
            page.paste(image.crop((left, top, left + side, top + side)).resize((high, high)), (wide + c * (high + 8), y))
    page.save(file, quality=88)


if __name__ == "__main__":
    with torch.no_grad():
        if sys.argv[1:] == ["read"]:
            read()
            sys.exit()
        kept = torch.load(KEPT)
        off = lambda v: normalize(v.to(CARD).float() - v.to(CARD).float().mean(0))
        place = {l: off(v) for l, v in kept["place"].items()}
        photos, one, two = off(kept["photos"]), off(kept["says"][0]), off(kept["says"][1])
        x = torch.cat(list(place.values()))
        print(f"{len(x)=} {len(photos)=}\nthe place, without boxes: a photo finds its caption in {first(photos, one):.0f}%, a caption the other one in {first(one, two):.0f}%")
        encoder.BOXES, encoder.KEPT = 2048, 8
        made = {}
        for how in "raised", "sentences", "random":
            torch.manual_seed(0)
            boxes = made[how] = Boxes(x)
            if how == "random":
                boxes.out.data = normalize(torch.randn_like(boxes.out))
                boxes.into.data = boxes.out.data.clone()
            if how == "raised":
                with torch.enable_grad():
                    boxes.learn(x)
            p, a, b = ((boxes(v) > 0).float() for v in (photos, one, two))
            same = lambda u, v: (u * v).sum(1).mean().item()
            loose = 1e-4 * torch.rand(len(p), 1, device=CARD)
            print(f"PICTURES {how:10} same boxes of 8: photo and caption {same(p, a):.2f}, two captions {same(a, b):.2f}, wrong caption {same(p, a.roll(1, 0)):.2f}   "
                  f"found with only which: photo to caption {first(p, a):.0f}%, caption to caption {first(a, b):.0f}%   missing in photos {(photos - boxes(photos) @ boxes.out).square().sum(1).mean():.2f}", flush=True)
        boxes = made["raised"]
        torch.save({"boxes": boxes.state_dict(), "many": 2048, "few": 8}, HERE / "pictures.pt")

        seen, said = boxes(photos), {l: boxes(place[l]) for l in ("eng", "fra")}
        strong = torch.stack([seen.topk(5, 0).values.mean(0), *(m.topk(3, 0).values.mean(0) for m in said.values())]).min(0).values
        best = strong.topk(300).indices.tolist()
        words = boxes(off(torch.cat([kept["not_yet"], kept["place"]["eng"]]))[:len(NOT_YET)])
        not_yet = (words > 0).sum(0).argmax().item()
        print(f"the box of not yet: {not_yet}, in {(words[:, not_yet] > 0).sum()} of {len(NOT_YET)}")
        row = lambda b: (b, [kept["said"][l][i] for l, k in (("eng", 4), ("fra", 3)) for i in said[l][:, b].topk(k).indices.tolist()], [kept["names"][i] for i in seen[:, b].topk(5).indices.tolist()])
        rows = [row(b) for b in random.Random(0).sample(best, 14)]
        sheet(rows, kept, HERE.parent / "data/pictures.jpg")
        sheet([row(b) for b in best[:14]], kept, HERE.parent / "data/pictures_strongest.jpg")
        for b, lines, names in rows + [row(not_yet)]:
            at = [kept["names"].index(n) for n in names]
            print(f"\nbox {b}\n   said   " + " | ".join(lines[:4]) + "\n   photos " + " | ".join(kept["captions"][i][0] for i in at))

        alive = torch.stack([(boxes(v) > 0).sum(0) >= 10 for v in place.values()]).all(0)
        by_photo, by_caption = (seen > 0).any(0), ((boxes(one) > 0) | (boxes(two) > 0)).any(0)
        dark = (alive & ~by_photo).nonzero().flatten().tolist()
        print(f"\ndark: {len(dark)} of {alive.sum()} boxes that are alive in six languages have no photo, and {(alive & ~by_caption).sum()} have no caption. {(alive & ~by_photo & ~by_caption).sum()} of these have no caption either. Not yet has {(seen[:, not_yet] > 0).sum()} photos and {(boxes(one)[:, not_yet] > 0).sum() + (boxes(two)[:, not_yet] > 0).sum()} of {2 * len(one)} captions")
        for b in best[:14]:
            print(f"   strongest {b}: " + " | ".join(row(b)[1][:2] + row(b)[1][4:5]) + "  ->  " + " | ".join(kept["captions"][i][0] for i in seen[:, b].topk(4).indices.tolist()))
        for b in dark:
            print(f"   {b}: " + " | ".join(row(b)[1][:3] + row(b)[1][4:6]))
