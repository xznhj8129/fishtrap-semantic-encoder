"""
DO MSP AND MAVLINK MEET?

What:    6,681 descriptions, without their names. Which MAVLink message is the same as an MSP one? And: two names that differ in one piece, such as
         x_acc and y_acc, are found by the machine. Is that step the same everywhere, also in the other protocol?
Why:     This is where the project comes from: the same waypoint in other words.
Expect:  The answers for 27 MSP messages were written down before.
Result:  11 of 27 first, 21 in three. By the words they share: 6 and 15. The step learned in MAVLink is right in MSP for 173 of 176 pairs, and some
         other step for 91 of 179.
Again:   Without the letters <|endoftext|> that were read after every text by mistake: 12 and 21 of 27, 171 of 176, and 92 of 179.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import sys; sys.path.insert(0,ENCODER)
from encoder import *
import xml.etree.ElementTree as ET, json, random, math
from collections import defaultdict
S=Path(SOFTWARE); D=S/"other_software/mavlink/mavlink/message_definitions/v1.0"
one=lambda t:re.sub(r"\s+"," "," ".join(t.itertext()) if t is not None else "").strip()
I=[]  # protocol, kind, name, text
for f in sorted(D.glob("*.xml")):
    if f.stem in ("test","python_array_test","all"): continue
    r=ET.parse(f).getroot()
    for m in r.findall(".//message"):
        fs=m.findall("field"); I.append(("MAV","message",m.get("name"),one(m.find("description"))+" "+" ".join(one(x) for x in fs)[:600]))
        for x in fs: I.append(("MAV","field",m.get("name")+"."+x.get("name"),one(x)+(f" In {x.get('units')}." if x.get("units") else "")))
    for e in r.findall(".//enum"):
        for x in e.findall("entry"): I.append(("MAV","entry",x.get("name"),one(x.find("description"))+" "+" ".join(one(q) for q in x.findall("param") if len(one(q))>8 and "Reserved" not in one(q))[:600]))
M=json.load(open(S/"GitRepos/inav_development/inav/docs/development/msp/msp_messages.json"))["messages"]
def flat(o):  # some lists are inside another one
    return [q for p in o.get("payload") or [] for q in ([p] if "name" in p and not p.get("payload") else flat(p))]
for n,m in M.items():
    fs=[p for part in ("request","reply") if m.get(part) for p in flat(m[part])] + [p for v in (m.get("variants") or {}).values() for part in ("request","reply") if v.get(part) for p in flat(v[part])]
    I.append(("MSP","message",n,(m.get("description") or "")+" "+" ".join(p.get("desc") or "" for p in fs)[:600]))
    for p in fs: I.append(("MSP","field",n+"."+p["name"],(p.get("desc") or "")+(f" In {p['units']}." if p.get("units") else "")))
I=[(a,b,c,re.sub(r"[`*]","",t).strip()) for a,b,c,t in I]; I=[q for q in dict.fromkeys(I) if len(q[3])>=12]
P=[]
for f in list((S/"other_software/mavlink/mavlink-devguide/en/services").glob("*.md"))+list((S/"other_software/mavlink/mavlink-devguide/en/guide").glob("*.md")):
    t=re.sub(r"```.*?```|<[^>]+>|\{#[^}]*\}","",f.read_text(),flags=re.S); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t)
    P+=[x.strip(" -*#>|") for x in re.split(r"(?<=[.!?:])\s+|\n+",t) if 30<=len(x.strip())<=250 and "|" not in x]
P=list(dict.fromkeys(P)); print("MAV things",len(I),Counter((a,b) for a,b,*_ in I),"sentences of prose",len(P))
json.dump([I,P],open("mav.json","w")); p=points([q[3][:900] for q in I]+P); torch.save(p,"mav.pt"); print("MAV points",tuple(p.shape))

import sys; sys.path.insert(0,ENCODER)
import json,random,math; from encoder import *; from collections import defaultdict
KEY={"MSP_RAW_GPS":["GPS_RAW_INT"],"MSP_ATTITUDE":["ATTITUDE"],"MSP_RC":["RC_CHANNELS","RC_CHANNELS_RAW"],"MSP_SET_RAW_RC":["RC_CHANNELS_OVERRIDE"],"MSP_MOTOR":["ACTUATOR_OUTPUT_STATUS","SERVO_OUTPUT_RAW"],"MSP_SERVO":["SERVO_OUTPUT_RAW"],"MSP_RAW_IMU":["RAW_IMU","SCALED_IMU","HIGHRES_IMU"],"MSP_WP":["MISSION_ITEM_INT","MISSION_ITEM"],"MSP_SET_WP":["MISSION_ITEM_INT","MISSION_ITEM"],"MSP_ALTITUDE":["ALTITUDE"],"MSP2_ADSB_VEHICLE_LIST":["ADSB_VEHICLE"],"MSP_ANALOG":["BATTERY_STATUS","SYS_STATUS"],"MSP2_INAV_ANALOG":["BATTERY_STATUS","SYS_STATUS"],"MSP_SET_RAW_GPS":["GPS_INPUT","HIL_GPS"],"MSP2_COMMON_SETTING":["PARAM_VALUE","PARAM_EXT_VALUE","PARAM_REQUEST_READ"],"MSP2_COMMON_SET_SETTING":["PARAM_SET","PARAM_EXT_SET"],"MSP_REBOOT":["MAV_CMD_PREFLIGHT_REBOOT_SHUTDOWN"],"MSP_RTC":["SYSTEM_TIME"],"MSP_SET_RTC":["SYSTEM_TIME"],"MSP_SONAR_ALTITUDE":["DISTANCE_SENSOR","RANGEFINDER"],"MSP_STATUS":["SYS_STATUS","HEARTBEAT"],"MSP2_SENSOR_OPTIC_FLOW":["OPTICAL_FLOW","OPTICAL_FLOW_RAD"],"MSP2_SENSOR_RANGEFINDER":["DISTANCE_SENSOR"],"MSP2_SENSOR_GPS":["GPS_INPUT","HIL_GPS"],"MSP2_SENSOR_AIRSPEED":["AIRSPEED"],"MSP_SET_HEAD":["MAV_CMD_CONDITION_YAW"],"MSP_NAV_STATUS":["NAV_CONTROLLER_OUTPUT","MISSION_CURRENT"]}
I,P=json.load(open("mav.json")); raw=torch.load("mav.pt",map_location=CARD); n=len(I); proto=[q[0] for q in I]; kind=[q[1] for q in I]; name=[q[2] for q in I]; text=[q[3] for q in I]
is_=lambda a,k:torch.tensor([i for i in range(n) if proto[i]==a and kind[i] in k],device=CARD)
x=normalize(raw-raw.mean(0)); print("RES A. ONE THING CHANGES. Names that differ in one piece are found by the machine. Then only their descriptions are looked at")
fam=defaultdict(dict)
for i in range(n):
    parts=re.split(r"[_.]",name[i])
    for k in range(len(parts)): fam[proto[i],kind[i],tuple(parts[:k]),tuple(parts[k+1:])].setdefault(parts[k].upper(),i)
pair=defaultdict(set)
for d in fam.values():
    w=sorted(d)
    if len(w)<=12:
        for a in range(len(w)):
            for b in range(a+1,len(w)):
                if text[d[w[a]]]!=text[d[w[b]]]: pair[w[a],w[b]].add((d[w[a]],d[w[b]]))
rows=[]; g=torch.Generator().manual_seed(0)
for (a,b),s in pair.items():
    s=sorted(s)
    if len(s)<6 or a.isdigit() or b.isdigit(): continue
    D=torch.stack([x[j]-x[i] for i,j in s]); m=len(D); ok=sum((D[i]@(D.sum(0)-D[i])>0).item() for i in range(m)); u_=normalize(D); same=((u_@u_.T).sum()-m)/(m*(m-1)); rows.append((same.item(),ok/m,m,a,b,s))
    
rows.sort(reverse=True); W=sum(r[2] for r in rows); print("RES  kinds of change with 6 pairs or more:",len(rows),"| right way round when that pair is left out: %.0f%% of %d (a coin: 50%%)"%(100*sum(r[1]*r[2] for r in rows)/W,W))
for r in rows[:16]+rows[-4:]: print("RES   %.2f  %3.0f%% of %3d  %s -> %s"%(r[0],100*r[1],r[2],r[3],r[4]),"| e.g.",name[r[5][0][0]])
print("\nRES B. MSP TO MAVLINK, no names"); tgt=torch.tensor([i for i in range(n) if proto[i]=="MAV" and (kind[i]=="message" or name[i].startswith("MAV_CMD"))],device=CARD)
c=lambda r:normalize(raw[r]-raw[r].mean(0)); mm=is_("MSP",("message",)); A,B=c(mm),c(tgt); sim=A@B.T
tok=lambda t:set(re.findall(r"[a-z]{3,}",t.lower())); df=Counter(w for i in mm.tolist()+tgt.tolist() for w in tok(text[i])); N=len(mm)+len(tgt)
ix={name[i]:k for k,i in enumerate(mm.tolist())}; tn=[name[i] for i in tgt.tolist()]; one=three=w1=w3=0; use=[k for k in KEY if k in ix]; print("RES  not in the file:",[k for k in KEY if k not in ix],"answers missing:",[a for v in KEY.values() for a in v if a not in tn])
for k in use:
    o=sim[ix[k]].argsort(descending=True)[:3].tolist(); got=[tn[j] for j in o]; q=tok(text[mm[ix[k]]]); sc=[sum(math.log(N/df[w])**2 for w in q&tok(text[i]))/math.sqrt(sum(math.log(N/df[w])**2 for w in tok(text[i]))+1e-9) for i in tgt.tolist()]; ow=[tn[j] for j in sorted(range(len(sc)),key=lambda j:-sc[j])[:3]]
    one+=got[0] in KEY[k]; three+=any(z in KEY[k] for z in got); w1+=ow[0] in KEY[k]; w3+=any(z in KEY[k] for z in ow); print("RES  ","OK " if got[0] in KEY[k] else "3rd" if any(z in KEY[k] for z in got) else " - ",k,"->",got)
print(f"RES  of {len(use)}: first {one}, in three {three} | by the words they share: first {w1}, in three {w3} | choices {len(tn)}")
print("\nRES C. THE WAYPOINT, field by field"); mf=is_("MAV",("field",)); F=c(mf); sf=is_("MSP",("field",)); G=c(sf)
for k,i in enumerate(sf.tolist()):
    if name[i].startswith("MSP_WP."): print("RES  ",name[i],"|",text[i][:70],"->",[name[j] for j in mf[(F@G[k]).argsort(descending=True)[:3]].tolist()])
print("\nRES D. SAME THING, OTHER NAME, inside MAVLink: closest descriptions with different words in the name")
al=is_("MAV",("message",)); s=x[al]@x[al].T; s.fill_diagonal_(-1); seen=0
for v in s.flatten().argsort(descending=True).tolist():
    a,b=al[v//len(al)].item(),al[v%len(al)].item()
    if a<b and not (set(name[a].split("_"))&set(name[b].split("_"))) : print("RES   %.2f"%s.flatten()[v],name[a],"=",name[b]); seen+=1
    if seen==10: break

x=normalize(raw-raw.mean(0)); c=lambda r:normalize(raw[r]-raw[r].mean(0))
cut=lambda s:[w.upper() for w in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+",s)]
def pairs(pr):
    fam=defaultdict(dict); out=defaultdict(dict)
    for i in range(n):
        if proto[i]!=pr: continue
        w=[y for z in name[i].split(".") for y in cut(z)]
        for k in range(len(w)): fam[kind[i],tuple(w[:k]),tuple(w[k+1:])].setdefault(w[k],i)
    for d in fam.values():
        w=sorted(d)
        if len(w)<=12:
            for a in range(len(w)):
                for b in range(a+1,len(w)):
                    i,j=d[w[a]],d[w[b]]; bare=lambda t:re.sub(r"\W+|\d+"," ",t.lower())
                    if text[i]!=text[j]: out[w[a],w[b]].setdefault((bare(text[i]),bare(text[j])),(i,j))
    good={}
    for k,v in out.items():  # every description only once, on either side
        s1,s2,keep=set(),set(),[]
        for (t1,t2),(i,j) in v.items():
            if t1 in s1 or t2 in s2 or t1==t2: continue
            s1.add(t1); s2.add(t2); keep.append((i,j))
        good[k]=keep
    return good
mv,ms=pairs("MAV"),pairs("MSP"); rows=[]
for (a,b),s in mv.items():
    if len(s)<5 or a.isdigit() or b.isdigit(): continue
    D=torch.stack([x[j]-x[i] for i,j in s]); m=len(D); ok=sum((D[i]@(D.sum(0)-D[i])>0).item() for i in range(m)); u_=normalize(D); rows.append((((u_@u_.T).sum()-m).item()/(m*(m-1)),ok/m,m,a,b,s))
rows.sort(reverse=True); W=sum(r[2] for r in rows); print("ONE without copies:",len(rows),"kinds of change, 5 different pairs or more. Left out, the right way round: %.0f%% of %d. Average sameness %.2f"%(100*sum(r[1]*r[2] for r in rows)/W,W,sum(r[0] for r in rows)/len(rows)))
for r in rows[:22]: print("ONE   %.2f %3.0f%% of %2d  %s -> %s   e.g. %s | %s"%(r[0],100*r[1],r[2],r[3],r[4],name[r[5][0][0]],name[r[5][0][1]]))
print("ONE worst:",[(r[3],r[4],round(r[0],2)) for r in rows[-6:]])
print("\nTWO learned in MAVLink, asked in MSP"); T=O=0
for k,s in sorted(ms.items(),key=lambda q:-len(q[1])):
    if k in mv and len(mv[k])>=3 and len(s)>=2 and not k[0].isdigit() and not k[1].isdigit():
        d=torch.stack([x[j]-x[i] for i,j in mv[k]]).mean(0); ok=sum(((x[j]-x[i])@d>0).item() for i,j in s); T+=len(s); O+=ok; print("TWO  ",k,"from",len(mv[k]),"MAVLink pairs:",ok,"of",len(s),"right in MSP | e.g.",name[s[0][0]],name[s[0][1]])
print("TWO   all together",O,"of",T,"(a coin: half)")
print("\nTHREE the waypoint with its surroundings: field and message together")
KEYF={"waypointIndex":"seq","action":"command","latitude":"x","longitude":"y","altitude":"z","param1":"param1","param2":"param2","param3":"param3"}
mf=[i for i in range(n) if proto[i]=="MAV" and kind[i]=="field"]; sf=[i for i in range(n) if name[i].startswith("MSP_WP.")]
allm=torch.tensor([i for i in range(n) if kind[i]=="message"],device=CARD); cm=dict(zip([name[i] for i in allm.tolist()],c(allm))); F=c(torch.tensor(mf,device=CARD)); G=normalize(raw[torch.tensor(sf,device=CARD)]-raw[torch.tensor([i for i in range(n) if proto[i]=="MSP" and kind[i]=="field"],device=CARD)].mean(0))
z=lambda v:(v-v.mean())/v.std(); ctx=z(torch.stack([cm.get(name[i].split(".")[0],torch.zeros(1024,device=CARD)) for i in mf])@cm["MSP_WP"]); r1=r2=0; done=set()
for k,i in enumerate(sf):
    f=name[i].split(".")[1]
    if f in done or f not in KEYF: continue
    done.add(f); a=z(F@G[k]); one=[name[mf[j]] for j in a.argsort(descending=True)[:1].tolist()][0]; two=[name[mf[j]] for j in (a+ctx).argsort(descending=True)[:3].tolist()]; want="MISSION_ITEM_INT."+KEYF[f]; alt="MISSION_ITEM."+KEYF[f]; r1+=one in(want,alt); r2+=two[0] in (want,alt); print("THREE ",f,"-> alone:",one,"| with its message:",two,"OK" if two[0] in (want,alt) else "want "+want)
print("THREE  right: alone",r1,", with its message",r2,"of",len(done),"| choices",len(mf))

mv,ms=pairs("MAV"),pairs("MSP")
has=lambda w,t:any(q.startswith(w.lower()) for q in re.findall(r"[a-z]+",t.lower()))
R=Counter(); L=[]
for k,q in ms.items():
    if k in mv and len(mv[k])>=3 and len(q)>=2 and not k[0].isdigit() and not k[1].isdigit():
        d=torch.stack([x[j]-x[i] for i,j in mv[k]]).mean(0)
        for i,j in q: w=has(k[0],text[i]) and has(k[1],text[j]); ok=((x[j]-x[i])@d>0).item(); R[w,ok]+=1; L+= [] if w else [(ok,k,text[i][:60],text[j][:60])]
print("LAST the changed word is written in both descriptions: right",R[True,True],"of",R[True,True]+R[True,False],"| not written in both: right",R[False,True],"of",R[False,True]+R[False,False])
for q in L[:8]: print("LAST   ",q)
# the control for the control: another change's direction, taken at random
import random; random.seed(0); ks=[k for k in mv if len(mv[k])>=3]; hit=tot=0
for k,q in ms.items():
    if k in mv and len(mv[k])>=3 and len(q)>=2:
        o=random.choice([z for z in ks if not set(z)&set(k)]); d=torch.stack([x[j]-x[i] for i,j in mv[o]]).mean(0); hit+=sum(((x[j]-x[i])@d>0).item() for i,j in q); tot+=len(q)
print("LAST with the direction of some other change:",hit,"of",tot)
from scipy.optimize import linear_sum_assignment as lsa
KEYF={"waypointIndex":"seq","action":"command","latitude":"x","longitude":"y","altitude":"z","param1":"param1","param2":"param2","param3":"param3"}
sf={name[i].split(".")[1]:i for i in range(n) if name[i].startswith("MSP_WP.")}; mi=[i for i in range(n) if name[i].startswith("MISSION_ITEM_INT.")]
a=list(KEYF); G=raw[torch.tensor([sf[f] for f in a],device=CARD)]; H=raw[torch.tensor(mi,device=CARD)]; S=normalize(G-G.mean(0))@normalize(H-H.mean(0)).T; r,c_=lsa(-S.cpu().numpy())
print("LAST inside MISSION_ITEM_INT, each field once:",[(a[u],"->",name[mi[v]].split(".")[1],"OK" if name[mi[v]].split(".")[1]==KEYF[a[u]] else "no") for u,v in zip(r,c_)]); print("LAST its fields:",[name[i].split(".")[1] for i in mi])
