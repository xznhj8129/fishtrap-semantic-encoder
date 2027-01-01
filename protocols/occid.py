"""
DOES THE MACHINE FIND THE CONCEPTS THAT A PERSON WROTE BY HAND?

What:    OCCID is an ontology that was written by hand. Only its core is used here, and nothing else of it. It says of each thing whether it is a concept or a representation: electric potential, and volts.
         units     A field of MSP or MAVLink goes in, only what it does. Which of 15 concepts of OCCID is the closest? The judge is the unit, which
                   MSP and MAVLink write next to the field: V is electric potential, and mAh is electric charge. The machine does not see the unit.
         parents   A representation goes in, only its name: volts. Does it find the concept that its author put it under, among all of them?
         above     An altitude: above what? The five answers are the ones of OCCID. The judge is a list of words, such as MSL and AGL.
         models    A whole model of OCCID goes in, as its name, its description and the names of its fields: GNSS solution. Does it find a message of
                   MAVLink, and one of MSP, that is about the same? The right ones for 14 models were written down by Claude before it was run.
         The same with the place on the map, with the boxes, and with only the words.

Why:     A concept written by hand and a thing that comes out of many texts should be the same fish. If the field lands on the concept, the two can be
         put together: the machine reads, and the concept of OCCID is the name of the place where it lands. "Altitude above what" was one of the
         things that the encoder did not know.

Expect:  (Claude, 31 December 2026, before it was run)
         units     the place 65% first, the boxes 45%, the words 30%. Luck 7%.
         parents   the place 45%, the boxes 25%, the words 30%.
         above     the place 60%, the boxes 45%, the words 45%. Luck 20%.
Seen:    The first three tests ran once with only the four files at the top of the core, before models was added and before all files were read:
         units, the place 53, the boxes 43 to 53, the words 40. parents 47, 39 to 54 and 37. above 49, 28 to 47 and 37.
         models    (Claude, before it was run) the place 60% in the first three, the boxes 45%, the words 40%.
Result:  With all 54 files: 343 models, of which 111 are concepts. In %, first. Models: first / in the first three, 25 questions.
                                       units   parents   above   models
         only the words                40      27        37      28 / 60
         the place on the map          52      33        44      64 / 80
         everyday boxes, only which    (41)    (22)      (54)    28 / 48
         all kinds, 16 of 8,192,       (50)    (37)      (66)    52 / 76      in brackets: every answer counts the same. The words: (52) (34) (65)
           only which
         A whole model finds its message much better than its words do, and this also goes through the boxes: 52 against 28. For a single field, the
         boxes were worse than the words (through.py). So a thing should go in whole, with what is around it.
         GNSS solution finds GPS2_RAW and MSP_RAW_GPS, IMU sample finds SCALED_IMU3 and MSP_RAW_IMU. Not found: the load of the processor.
         Electric potential, time and temperature are found well. A distance is taken for the error of a place, and an electric charge for a current.
         Above is too small to say much: 57 fields, and 38 of them are above the sea.

    python occid.py          after igor.py, which reads the fields
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import yaml
from through import *
from igor import Mt, hum

CORE = Path(DEEP, "occid/occid_v1/lib/schema/core")
UNIT = {   # the concept in OCCID, and the units that MSP and MAVLink write for it
    "ElectricPotential": r"^[mcd]?V$", "ElectricCurrent": r"^[mcd]?A$", "ElectricPower": r"^m?W$", "ElectricCharge": r"^[mc]?Ah$", "Energy": r"^(hJ|mWh|J)$",
    "Temperature": r"^c?degC$", "Distance": r"^[cmdk]?m(E4)?$", "Angle": r"^(c|d)?deg(E[57]|/2)?$|^m?rad$|^(centi-|deci-)?degrees$", "Ratio": r"^[dc]?%$", "Frequency": r"^[MkG]?Hz$",
    "Time": r"^(us|ms|ds|cs|s|min|ns)$", "VelocityVector": r"^[cdm]?m/s$|^km/h$", "AngularVelocityVector": r"^(m?rad|c?deg|ddeg|degrees)/s$", "ByteCount": r"^(bytes|[KM]iB)$", "LocationUncertainty": None}
ABOVE = {"SEA_LEVEL": r"\b[AH]?MSL\b|sea level", "WGS84_ELLIPSOID": r"ellipsoid", "TERRAIN": r"\bAGL\b|above ground|above terrain|terrain height", "RELATIVE": r"above home|relative to home|home altitude|above takeoff", "BAROMETRIC": r"[Bb]aro"}

SAME = {   # a model of OCCID, and the messages that are about the same
    "GnssSolution": "GPS_RAW_INT GPS2_RAW HIL_GPS GPS_INPUT MSP_RAW_GPS MSP_SET_RAW_GPS MSP2_SENSOR_GPS MSP_GPSSTATISTICS",
    "ElectricalResourceState": "BATTERY_STATUS BATTERY_STATUS_V2 BATTERY_INFO SMART_BATTERY_INFO MSP_ANALOG MSP2_INAV_ANALOG MSP_BATTERY_STATE",
    "EulerAngles": "ATTITUDE AHRS2 AHRS3 MSP_ATTITUDE",
    "ImuSample": "RAW_IMU SCALED_IMU SCALED_IMU2 SCALED_IMU3 HIGHRES_IMU HIL_SENSOR MSP_RAW_IMU",
    "AutopilotMissionState": "MISSION_CURRENT MISSION_COUNT MSP_NAV_STATUS MSP_WP_GETINFO",
    "RuntimeLoadState": "SYS_STATUS MSP_STATUS MSP_STATUS_EX MSP2_INAV_STATUS",
    "Waypoint": "MISSION_ITEM MISSION_ITEM_INT MSP_WP MSP_SET_WP",
    "SignalQuality": "RADIO_STATUS RADIO MLRS_RADIO_LINK_STATS MSP2_COMMON_SET_MSP_RC_LINK_STATS",
    "ControlOverride": "RC_CHANNELS_OVERRIDE MANUAL_CONTROL MSP_SET_RAW_RC",
    "Airspeed": "AIRSPEED VFR_HUD AIRSPEED_AUTOCAL MSP2_INAV_AIR_SPEED MSP2_SENSOR_AIRSPEED",
    "FirmwareInfo": "AUTOPILOT_VERSION COMPONENT_INFORMATION_BASIC MSP_FC_VERSION MSP_FC_VARIANT MSP_BUILD_INFO",
    "ControlAttitudeSetpoint": "SET_ATTITUDE_TARGET ATTITUDE_TARGET",
    "LoiterOrbit": "ORBIT_EXECUTION_STATUS",
    "ImagingSensorState": "CAMERA_FOV_STATUS CAMERA_SETTINGS GIMBAL_DEVICE_ATTITUDE_STATUS GIMBAL_MANAGER_STATUS"}


def whole(models, m):
    return f"{hum(m)}. {models[m].get('description') or ''}".strip()


def whole_things(models):
    """The models that are asked, and all messages, each with everything that is in it: the texts, and their places."""
    told = {m: f"{whole(models, m)}. It has: {', '.join(hum(f) for f in v['fields'])}" for m, v in models.items() if v.get("fields")}
    heard = [f"{Mt[w][0]} It has: {', '.join(g[3] for g in switch.G if (g[0], g[1]) == w)}"[:900] for w in WHERE]
    other = points(heard)
    for p in "CoT", "MSP", "MAV":
        mine = [n for n, (q, _) in enumerate(WHERE) if q == p]
        other[mine] = normalize(other[mine] - other[mine].mean(0))
    usual = points(list(told.values())).mean(0)
    told = [told[m] for m in SAME]
    return told, heard, normalize(points(told) - usual), other


def found(asked, among, show):
    """Is one of the right messages in the first three, for MAVLink and for MSP?"""
    hit, line = [], []
    for i, (model, right) in enumerate(SAME.items()):
        right = set(right.split())
        for p in "MAV", "MSP":
            mine = [n for n, (q, _) in enumerate(WHERE) if q == p]
            if right & {WHERE[n][1] for n in mine}:
                best = [WHERE[mine[j]][1] for j in (normalize(asked[i], dim=0) @ normalize(among[mine]).T).topk(3).indices.tolist()]
                hit.append((best[0] in right, bool(right & set(best))))
                line.append(f"   {model:24} {'yes' if best[0] in right else 'then' if right & set(best) else 'no':4} {', '.join(best)}")
    if show:
        print("\n-- models, and the messages where they landed", *line, sep="\n")
    return f"models {100 * sum(h[0] for h in hit) / len(hit):3.0f} / {100 * sum(h[1] for h in hit) / len(hit):3.0f}"


def core():
    """The things and the lists of the core."""
    models, enums = {}, {}
    for file in sorted(CORE.rglob("*.schema.yaml")):
        if {"old", ".old", ".claude"} & set(file.relative_to(CORE).parts):
            continue
        part = yaml.safe_load(file.read_text())
        models.update(part.get("models") or {})
        enums.update({k: [str(v).split(" = ")[0] for v in values] for k, values in (part.get("enums") or {}).items()})
    return models, enums


def first(asked, among, right):
    """The right one first, in %. The same for every answer that there is, so that a common one does not count more."""
    best = (normalize(asked) @ normalize(among).T).argmax(1)
    hit = (best == right).float()
    each = torch.stack([hit[right == r].mean() for r in right.unique()])
    return 100 * hit.mean().item(), 100 * each.mean().item(), best


if __name__ == "__main__":
    with torch.no_grad():
        models, enums = core()
        name = lambda m: hum(m)
        print(f"{len(models)=} {len(enums)=} concepts={sum(m['semantic_role'] == 'concept' for m in models.values())}")

        rows, right = [], []
        for i, g in enumerate(switch.G):
            if g[0] != "CoT":
                for c, (concept, unit) in enumerate(UNIT.items()):
                    if unit and re.search(unit, g[4]) and not (g[4] == "us" and re.search(r"RC channel|[Ss]ervo|PWM", g[3])):
                        rows.append(i); right.append(c)
        high, above = [], []
        for i, g in enumerate(switch.G):
            said = [n for n, (_, r) in enumerate(ABOVE.items()) if re.search(r, g[3])]
            if len(said) == 1 and re.search(r"[Aa]lt|[Hh]eight|HAE", g[3] + g[2]):
                high.append(i); above.append(said[0])
        parents = list(dict.fromkeys(m["parent"] for m in models.values() if m.get("parent") in models))
        children = [m for m, v in models.items() if v.get("parent") in models and m not in parents]
        up = [parents.index(models[m]["parent"]) for m in children]
        print(f"{len(rows)=} {len(high)=} {len(children)=} {len(parents)=}")

        tests = {  # what is asked, among what, and the right one
            "units": ([DOES[i] for i in rows], [whole(models, m) for m in UNIT], right),
            "parents": ([name(m) for m in children], [name(m) for m in parents], up),
            "above": ([DOES[i] for i in high], [f"altitude above {hum(a)}" for a in ABOVE], above),
        }
        home = [whole(models, m) for m in models]
        usual = points(home).mean(0)   # how OCCID always talks
        seen = {}
        told, heard, ours, other = whole_things(models)
        for test, (asked, among, _) in tests.items():
            a = points(asked)
            if test == "parents":
                a = normalize(a - usual)
            else:   # a field is already without what its protocol always says
                line = torch.empty(len(NAMES), 1024, device=CARD)
                for r in PROTOCOLS.values():
                    line[r] = switch.cen(switch.Z["line"][0], r.cpu())
                a = line[torch.tensor(rows if test == "units" else high, device=CARD)]
            seen[test] = a, normalize(points(among) - usual)
        ways = {
            "only the words": None,
            "the place on the map": lambda x: x,
            "everyday boxes": raised_before("boxes.pt"),
            "documents and code too, 16 of 8,192": raised_before("depth/raised_8192_16_0.pt"),
        }
        limits = {"everyday boxes": 8, "documents and code too, 16 of 8,192": 16}
        print("First, in %, and in brackets when every answer counts the same")
        for way, cut in ways.items():
            out = []
            for test, (asked, among, right_) in tests.items():
                right_ = torch.tensor(right_, device=CARD)
                if cut is None:
                    bag = words(asked + among)
                    a, b = bag[:len(asked)], bag[len(asked):]
                else:
                    encoder.KEPT = limits.get(way)
                    a, b = (cut(x) for x in seen[test])
                hit, even, best = first(a, b, right_)
                text = f"{test} {hit:3.0f} ({even:3.0f})"
                if way in limits:
                    text += f", only which {first((a > 0).float(), (b > 0).float(), right_)[1]:3.0f}"
                out.append(text)
                if way == "the place on the map":
                    print(f"\n-- {test}, the place: what it was, and where it landed")
                    answers = among
                    for r in right_.unique().tolist():
                        landed = Counter(answers[j][:34] for j in best[right_ == r].tolist()).most_common(3)
                        print(f"   {answers[r][:40]:40} {(right_ == r).sum():4}  ", ", ".join(f"{k} {n}" for k, n in landed))
            if cut is None:
                bag = words(told + heard)
                out.append(found(bag[:len(told)], bag[len(told):], False))
            else:
                out.append(found(cut(ours), cut(other), way == "the place on the map"))
                if way in limits:
                    out[-1] += ", only which " + found((cut(ours) > 0).float(), (cut(other) > 0).float(), False)[7:]
            print(f"WAY {way:38}", "    ".join(out), flush=True)
        for c, unit in UNIT.items():  # the closest field of each protocol, for every concept
            near = normalize(points([whole(models, c)]) - usual) @ line.T
            print(f"\n{c}", *(f"{p}: " + " | ".join(f"{NAMES[r[i]]} ({DOES[r[i]][:45]})" for i in near[0, r].topk(2).indices.tolist()) for p, r in PROTOCOLS.items()), sep="\n      ")
