"""
EVERYTHING THAT IS KNOWN ABOUT A FIELD

What:    Collects for each field its line, its message, its values, its unit, and the documentation about it, and reads all of that. switch.py uses
         it.
Why:     A field alone is one line. What is around it may help.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import sys; sys.path.insert(0,ENCODER)
from encoder import *; import json,math,xml.etree.ElementTree as ET,numpy as np; from collections import defaultdict
S=HERE.parents[2]; SCR=Path(WORK); XS="{http://www.w3.org/2001/XMLSchema}"
one=lambda s:re.sub(r"\s+"," ",re.sub(r"[`*]","",s or "")).strip()
hum=lambda n:re.sub(r"\s+"," ",re.sub(r"(?<=[a-z0-9])(?=[A-Z])"," ",n.replace("_"," "))).lower().strip()
def values(names):
    names=[n for n in names if not re.search(r"ENUM_END|_COUNT$|_source",n)]; p=0
    if len(names)>1:
        w=[n.split("_") for n in names]
        while all(len(q)>p+1 and q[p]==w[0][p] for q in w): p+=1
    return "One of: "+", ".join(hum("_".join(n.split("_")[p:])) for n in names[:24]) if names else ""
G=[]  # p, message, field, does, unit, values
Mt={} # (p,message) -> [does, docs paragraphs]
# --- MAVLink
D=S/"other_software/mavlink/mavlink/message_definitions/v1.0"; en=defaultdict(list); xs=[ET.parse(f).getroot() for f in sorted(D.glob("*.xml")) if f.stem not in("test","python_array_test","all")]
for r in xs:
    for e in r.iter("enum"): en[e.get("name")]+=[x.get("name") for x in e.iter("entry")]
for r in xs:
    for m in r.iter("message"):
        Mt["MAV",m.get("name")]=[one(m.findtext("description")),[]]
        for f in m.iter("field"):
            if f.get("name") not in("target_system","target_component"): G.append(("MAV",m.get("name"),f.get("name"),one("".join(f.itertext())),f.get("units") or ("enum" if f.get("enum") else ("text" if "char[" in f.get("type") else "")),values(en.get(f.get("enum"),[]))))
for f in (S/"other_software/mavlink/mavlink-devguide/en/services").glob("*.md"):
    t=re.sub(r"```.*?```|<!--.*?-->","",f.read_text(),flags=re.S); t=re.sub(r"\{#[^}]*\}|<[^>]+>|:::\s*\w*","",t); t=re.sub(r"!?\[([^\]]*)\]\([^)]*\)",r"\1",t); head=f.stem; top=next((one(x) for x in t.split("\n") if len(x)>60 and not x.startswith("#")),"")
    for x in t.split("\n"):
        if x.startswith("#"): head=one(x.strip("# ")); continue
        x=one(x.replace("|"," ").strip(" -|"))
        if len(x)<30: continue
        for w in set(re.findall(r"\b[A-Z][A-Z0-9_]{4,}\b",x)):
            if ("MAV",w) in Mt: Mt["MAV",w][1].append((head+": "+x)[:500])
    for w in {w for (p,w) in Mt if p=="MAV" and re.search(r"\b"+w+r"\b",t)}: Mt["MAV",w][1].insert(0,top[:400])
# --- MSP: the reference of INAV
B=S/"GitRepos/inav_development/inav/docs/development/msp"; E_=json.load(open(B/"inav_enums.json"))["enums"]; J=json.load(open(B/"msp_messages.json"))["messages"]
def fl(o):
    for p in (o or {}).get("payload") or []:
        if "payload" in p: yield from fl(p)
        else: yield p
for n,m in J.items():
    Mt["MSP",n]=[one(m.get("description")),[one(m.get("notes"))] if len(one(m.get("notes")))>12 else []]; seen=set()
    for v in [m,*(m.get("variants") or {}).values()]:
        for h in ("request","reply"):
            for p in fl(v.get(h)):
                k=(p["name"],one(p.get("desc")))
                if k in seen: continue
                seen.add(k); u=p.get("units") or ""; e=E_.get(p.get("enum") or "",{}); G.append(("MSP",n,p["name"],one(p.get("desc")),"enum" if p.get("enum") else "text" if p.get("ctype")=="char" else "bitmask" if p.get("bitmask") else u,values([k for k in e if not k.startswith("_")])))
# --- CoT
def short(t):
    o=""
    for q in re.split(r"(?<=[.!?])\s+(?=[A-Z])",re.sub(r"\((DEPRECATED|REVISED|NEW)\)","",one(t))):
        if o and len(o)+len(q)>260: break
        o+=" "+q
    return o.strip()[:400]
def go(x,own,doc):
    for c in x:
        n=c.get("name"); d=short(" ".join("".join(t.itertext()) for t in c.findall(XS+"annotation/"+XS+"documentation")))
        if c.tag==XS+"attribute" and n and n!="version" and len(d)>8:
            Mt.setdefault(("CoT",own),[doc,[]]); G.append(("CoT",own,n,d,"",""))
        el=c.tag==XS+"element" and n; go(c,n if el else own,d if el else doc)
for f in sorted((HERE.parent/"data/tak_xsd_schema/mitre").glob("*.xsd")): go(ET.parse(f).getroot(),f.stem,"")
G=[g for g in dict.fromkeys(G) if len(g[3])>5]
# --- what kind of thing is it?
KIND=[("angrate",r"^(rad/s|deg/s|cdeg/s|mrad/s|ddeg/s|degrees/s|deci-degrees/s)$|degrees per second"),("speed",r"^([cdm]?m/s(\*5)?|km/h|cm/s)$|meters per second|(meters|cm) ?/ ?s"),("accel",r"^(m/s/s|c?mG?/s\^2|mG|G)$"),("angle",r"^(c|d)?deg(E[57]|/2)?$|^rad$|^deg ?\* ?1e7$|^1e-7 deg$|^deg ?\* ?1[0-9]*$|^deci-degrees$|^degrees$|^centi-degrees$|\bin degrees\b|degrees\)|Latitude|Longitude|respect to true north"),("length",r"^[cmdk]?m(E4)?$|^cm\b|\bmeters\b"),("time",r"^(us|ms|ds|cs|s|min|ns)$|^Seconds$|time ?stamp|\bISO 8601\b|Time this|starting time|ending time"),("volt",r"^[mcd]?V$|^V "),("amp",r"^[mcd]?A$"),("charge",r"^m?Ah|^cAh|^hJ$|^mWh|mAh"),("percent",r"^[dc]?%$"),("temp",r"^c?degC$|°C"),("freq",r"^[MkG]?Hz$|\bMHz\b"),("press",r"^(h?Pa|mbar)$"),("bytes",r"^(bytes|Ki?B|MiB)|\(bytes\)"),("pixel",r"^d?pix$|\(in pixels\)"),("pwm",r"^PWM"),("text",r"^text$|e-mail|Phone number|host name|\bURL\b|call sign"),("enum",r"^(enum|Enum)$"),("bitmask",r"^(bitmask|Bitmask)$"),("count",r"^(Count|Index|index)$"),("bool",r"^Boolean$|^\(?True if")]
def kind(g):
    u,d=g[4],g[3]
    if u=="us" and re.search(r"RC channel|[Ss]ervo|PWM",d): return "pwm"
    for k,r in KIND:
        if (u and re.search(r,u)) or (not u and re.search(r,d)): return k
    return ""
K=np.array([kind(g) for g in G]); P=np.array([g[0] for g in G]); print("IGOR fields",Counter(P),"| kind known",{p:round(float((K[P==p]!="").mean()),2) for p in("MAV","MSP","CoT")},"| with values",{p:sum(bool(g[5]) for g in G if g[0]==p) for p in("MAV","MSP")},"| messages with documentation",{p:sum(bool(v[1]) for k,v in Mt.items() if k[0]==p) for p in("MAV","MSP")})
if __name__=="__main__":
    line=[g[3] for g in G]; ins=[(Mt[g[0],g[1]][0][:220]+" In it: "+g[3])[:600] for g in G]; val=[g[5] or "nothing" for g in G]; nam=[hum(g[1])+": "+hum(g[2]) for g in G]; mk=list(Mt); md=[Mt[k][0] or "nothing" for k in mk]; para=[(i,x) for i,k in enumerate(mk) for x in Mt[k][1][:14]]
    allt=list(dict.fromkeys(line+ins+val+nam+md+[x for _,x in para])); print("IGOR texts",len(allt),flush=True)
    q=points(allt).cpu(); from sentence_transformers import SentenceTransformer
    m=SentenceTransformer("sentence-transformers/all-mpnet-base-v2",device=CARD).encode(allt,convert_to_tensor=True,normalize_embeddings=True,batch_size=128).cpu().float(); at={t:i for i,t in enumerate(allt)}
    def mean(H): out=torch.zeros(len(mk),H.shape[1]); n=torch.zeros(len(mk)); [(out[i].add_(H[at[x]]),n[i].add_(1)) for i,x in para]; return out/n.clamp(min=1)[:,None],n>0
    dq,has=mean(q); dm,_=mean(m); torch.save({"G":G,"K":K.tolist(),"mk":mk,"has":has,**{h:(q[[at[t] for t in T]],m[[at[t] for t in T]]) for h,T in {"line":line,"ins":ins,"val":val,"nam":nam,"md":md}.items()},"doc":(dq,dm)},SCR/"igor.pt"); print("IGOR ready")
