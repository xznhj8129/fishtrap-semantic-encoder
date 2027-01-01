"""
IS IT TRUE THAT THIS IS ONE OF THOSE?

What:    In OCCID every model has one parent, and "every parent edge means semantic is-a" (idl_spec.md, 11). The compiler checks that the parent is
         there. It cannot check that it is true. Here each model looks for its parent, among all models that are a parent or a concept. When its own
         parent is far down the list, it is doubted, and the closest ones are shown.

Why:     A schema can say no to how something is written, and not to what it means. That no was missing.

Judge:   The author wrote a doubt next to five models in the files: TransportCounters, TransportError, ProtocolEventMessage, PlanContingency and
         Delta. The machine does not see these comments. The doubt about Delta is about a field, and not about its
         parent, so four count. Are they higher on the list of doubts than the others? A coin: 50%.

Expect:  (Claude, 31 December 2026, before it was run) The own parent is the closest in 35%, and in the first ten in 75%. The four are more doubted than
         75% of the others.
Result:  No. The own parent is the closest in 23%, and in the first ten in 62%. The four are at 34, 42, 34 and 87%: 49% on average, a coin.
         It sees what is near, and not what is one of those: a dog is near a leash. But 20 of the 45 most doubted ones have the parent Struct, such as
         uncertainty, bearing, text and time range. That is how they are written, and not what they are.

    python doubt.py
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
from occid import *

DOUBTED = "TransportCounters", "TransportError", "ProtocolEventMessage", "PlanContingency"

if __name__ == "__main__":
    with torch.no_grad():
        models = core()[0]
        full = lambda m: whole(models, m) + (f" It has: {', '.join(hum(f) for f in models[m]['fields'])}" if models[m].get("fields") else "")
        names = list(models)
        x = points([full(m) for m in names])
        x = normalize(x - x.mean(0))
        above = {models[m].get("parent") for m in names}
        can = [i for i, m in enumerate(names) if m in above or models[m]["semantic_role"] == "concept"]
        asked = [m for m in names if models[m].get("parent") in models]
        rows = []
        for m in asked:
            i = names.index(m)
            s = x[i] @ x[can].T
            s[[n for n, c in enumerate(can) if c == i]] = -9
            order = [names[can[n]] for n in s.argsort(descending=True).tolist()]
            rows.append((order.index(models[m]["parent"]), m, models[m]["parent"], order[:3]))
        place = torch.tensor([r[0] for r in rows])
        print(f"{len(rows)=} {len(can)=} own parent first {100 * (place == 0).float().mean():.0f}%, in the first ten {100 * (place < 10).float().mean():.0f}%")
        for r in rows:
            if r[1] in DOUBTED:
                print(f"the author doubted: {r[1]} is a {r[2]}: place {r[0] + 1}, more doubted than {100 * (place < r[0]).float().mean():.0f}%. Closest: {', '.join(r[3])}")
        print("\nmost doubted")
        for r in sorted(rows, reverse=True)[:45]:
            print(f"  {r[0] + 1:4}  {r[1]} is a {r[2]}?   closest: {', '.join(r[3])}")
