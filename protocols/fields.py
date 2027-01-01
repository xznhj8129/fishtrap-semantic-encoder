"""
The fields are the words, and a message is a sentence. Finds which MAVLink message and fields mean the same as an MSP one.
It only gets what each thing does. The names and the units are written next to it afterwards.

    python fields.py                              every MSP message, to msp_to_mavlink.md
    python fields.py MSP2_SENSOR_GPS              the closest MAVLink message, field by field
    python fields.py MSP_RAW_GPS GPS_RAW_INT      these two, field by field

The first run turns everything into points (about 2 minutes) and keeps them in fields.pt.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from encoder import CARD, HERE, points  # points: a sentence becomes 1,024 numbers, with Qwen3-Embedding-0.6B

import torch
from scipy.optimize import linear_sum_assignment
from torch.nn.functional import normalize

SOFTWARE = HERE.parents[2]
MAVLINK = SOFTWARE / "other_software/mavlink/mavlink/message_definitions/v1.0"
MSP = SOFTWARE / "GitRepos/inav_development/inav/docs/development/msp/msp_messages.json"
CLOSE = 0.3    # a pair below this is not a pair
ENOUGH = 3     # messages with fewer pairs than this have too little to go by
SKIP = {"target_system", "target_component"}  # in nearly every MAVLink message: they say who it is for
TESTS = {"test", "python_array_test", "all"}


@dataclass
class Field:
    name: str
    does: str
    unit: str


@dataclass
class Message:
    name: str
    does: str
    fields: list


def clean(text):
    return re.sub(r"\s+", " ", re.sub(r"[`*]", "", text)).strip()


def mavlink():
    for file in sorted(MAVLINK.glob("*.xml")):
        if file.stem not in TESTS:
            for m in ET.parse(file).getroot().iter("message"):
                yield Message(m.get("name"), clean(m.findtext("description") or ""), [Field(f.get("name"), clean("".join(f.itertext())), f.get("units") or "") for f in m.iter("field")])


def inside(part):
    """The fields of one half of an MSP message. Some lists are inside another one."""
    for f in (part or {}).get("payload") or []:
        if "payload" in f:
            yield from inside(f)
        else:
            yield Field(f["name"], clean(f.get("desc") or ""), f.get("units") or "")


def msp():
    for name, m in json.loads(MSP.read_text())["messages"].items():
        halves = [half for one in [m, *(m.get("variants") or {}).values()] for half in (one.get("request"), one.get("reply"))]
        yield Message(name, clean(m.get("description") or ""), [f for half in halves for f in inside(half)])


def worth(messages):
    """Leaves out fields that say nothing, are there twice, or are one of a long row (chan1, chan2, ... chan18)."""
    kept = {}
    for m in messages:
        row = Counter(re.sub(r"\d+", "", f.does) for f in m.fields)
        once = {}
        for f in m.fields:
            bare = re.sub(r"\d+", "", f.does)
            if len(f.does) >= 6 and f.name not in SKIP:
                once.setdefault(bare if row[bare] > 4 else f.name, f)
        m.fields = list(once.values())
        if m.fields:
            kept[m.name] = m
    return kept


class Protocol:
    def __init__(self, messages, point):
        self.messages = messages
        self.fields = {name: [] for name in messages}
        rows = [(m.name, f) for m in messages.values() for f in m.fields]
        # what a protocol always says is taken off: how it talks is not what it means
        field = torch.stack([point[f.does] for _, f in rows])
        for (name, _), x in zip(rows, normalize(field - field.mean(0))):
            self.fields[name].append(x)
        self.fields = {name: torch.stack(x) for name, x in self.fields.items()}
        whole = torch.stack([point[said(m)] for m in messages.values()])
        self.whole = dict(zip(messages, normalize(whole - whole.mean(0))))


def said(m):
    return f"{m.does} {' '.join(f.does for f in m.fields)[:600]}"


def pair_off(a, b, inner=True):
    """One from here, one from there, so that all of them together are as close as they can be. What is left over has no partner."""
    close = a @ b.T
    together = close
    if inner and min(len(a), len(b)) > 2:  # what all fields of a message share does not say which one is which
        together = close + normalize(a - a.mean(0)) @ normalize(b - b.mean(0)).T
    here, there = linear_sum_assignment(-together.cpu().numpy())
    return [(i, j, close[i, j].item()) for i, j in zip(here.tolist(), there.tolist()) if close[i, j] > CLOSE]


def closest(name, one, other):
    """The fields paired off, and the message as a whole. Both count the same."""
    a = one.fields[name]
    fields = torch.tensor([sum(s - CLOSE for *_, s in pair_off(a, b, inner=False)) / (len(a) * len(b)) ** 0.5 for b in other.fields.values()], device=CARD)
    whole = torch.stack(list(other.whole.values())) @ one.whole[name]
    if fields.max() > 0:
        whole = (whole - whole.mean()) / whole.std() + (fields - fields.mean()) / fields.std()
    names = list(other.messages)
    return [names[i] for i in whole.topk(3).indices.tolist()]


def page(a, b, pairs, then=()):
    out = [f"## {a.name} = {b.name}", ""]
    if then:
        out += [f"Then {', '.join(then)}.", ""]
    out += ["| MSP | unit | MAVLink | unit | sure |", "|---|---|---|---|---|"]
    for i, j, sure in sorted(pairs, key=lambda p: -p[2]):
        out.append(f"| {a.fields[i].name} | {a.fields[i].unit} | {b.fields[j].name} | {b.fields[j].unit} | {sure:.2f} |")
    left = [f.name for i, f in enumerate(a.fields) if i not in {p[0] for p in pairs}]
    right = [f.name for j, f in enumerate(b.fields) if j not in {p[1] for p in pairs}]
    return "\n".join(out + ["", f"Only in MSP: {', '.join(left) or 'nothing'}", "", f"Only in MAVLink: {', '.join(right) or 'nothing'}", ""])


if __name__ == "__main__":
    ours, theirs = worth(msp()), worth(mavlink())
    texts = sorted({t for m in [*ours.values(), *theirs.values()] for t in [said(m), *(f.does for f in m.fields)]})
    if not (HERE / "protocols/fields.pt").exists():
        torch.save(dict(zip(texts, points(texts).cpu())), HERE / "protocols/fields.pt")
    point = {t: x.to(CARD) for t, x in torch.load(HERE / "protocols/fields.pt").items()}
    ours, theirs = Protocol(ours, point), Protocol(theirs, point)

    asked = sys.argv[1:]
    done = []
    for name in asked[:1] or ours.messages:
        best, *then = asked[1:] or closest(name, ours, theirs)
        pairs = pair_off(ours.fields[name], theirs.fields[best])
        done.append((sum(s for *_, s in pairs), len(pairs), name, page(ours.messages[name], theirs.messages[best], pairs, then)))
    if asked:
        print(done[0][-1])
        sys.exit()
    done.sort(reverse=True)
    good, few = [d for d in done if d[1] >= ENOUGH], [d for d in done if d[1] < ENOUGH]
    head = f"# MSP to MAVLink, by meaning\n\nMade by a machine that never saw the names. **Many of these are wrong, and nobody has checked them.**\n\n*Sure* says how close two descriptions are. 1 is the same.\n\n{len(good)} of {len(done)} messages have at least {ENOUGH} fields that pair off, the most paired first.\n"
    (HERE / "protocols/msp_to_mavlink.md").write_text("\n".join([head, *(d[-1] for d in good), "## Too little to go by", "", ", ".join(sorted(d[2] for d in few)), ""]))
    print(f"{len(good)=} {len(few)=} {sum(d[1] for d in good)=}")
