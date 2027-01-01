"""
DOES THE WHOLE SENTENCE HELP?

What:    The same test, with 120 troubles that were told three times by two other models, and with models that read the whole sentence at once.
Why:     The 92 evenings were written by Claude, and could be too easy. And perhaps the meaning is not in the words.
Expect:  Nothing was written down before it was run.
Result:  Yes. In the first three, strangers: dictionaries about 35%, mpnet 86%.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import json,math,random,time,sys
from collections import Counter
import doors as D
import numpy as np
S=json.load(open(REPO+"/guy/worlds/strangers.json"))
SETS={"mine, 92":(D.A,[(i,b) for i,b in enumerate(D.B)]),"strangers, 120":([t["say"][0] for t in S],[(i,x) for i,t in enumerate(S) for x in t["say"][1:]])}
def bag(f): 
    def g(s):
        c=Counter()
        for w in D.words(s): c.update(f(w))
        return c
    return g
def cross(f):  # what two or more words of the sentence bring together counts, the rest only if nothing crosses
    def g(s):
        c=bag(f)(s); own=set(D.words(s)); x={k:v for k,v in c.items() if v>1 or k in own}
        return Counter(x)
    return g
def score(ea,qs,power=1):
    N=len(ea); n=Counter(x for e in ea for x in e); first=three=0
    for i,q in qs:
        sc=[sum(math.log(N/n[x])*(min(q[x],e[x])**power) for x in q.keys()&e.keys()) for e in ea]
        o=sorted(range(N),key=lambda j:-sc[j]); top=[j for j in o if sc[j]>=sc[o[0]]-1e-9]
        first+=(i in top)/len(top) if sc[o[0]]>0 else 0; three+=i in o[:3] and sc[o[0]]>0
    return 100*first/len(qs),100*three/len(qs)
P2=D.d_people2; SY=D.d_syn
def two(w):
    o=set(P2(w))
    for x in D.U.get(w,[])[:8]: o|={t for _,t in D.U.get(x[1],[])[:5]}
    return o
G={"spelling":bag(D.d_spell),"WordNet":bag(D.d_wordnet),"HowNet":bag(D.d_hownet),"people":bag(P2),"people, two steps":bag(two),"people, where words cross":cross(P2),"people two steps, crossing":cross(two)}
res={}
for k,g in G.items():
    res[k]=[score([g(a) for a in A],[(i,g(q)) for i,q in Q]) for A,Q in SETS.values()]
def dense(name):
    from sentence_transformers import SentenceTransformer
    m=SentenceTransformer(name,device="cpu"); out=[]
    for A,Q in SETS.values():
        a=m.encode(A,normalize_embeddings=True); q=m.encode([x for _,x in Q],normalize_embeddings=True); s=q@a.T; o=(-s).argsort(1); g=np.array([i for i,_ in Q])
        out.append((100*(o[:,0]==g).mean(),100*(o[:,:3]==g[:,None]).any(1).mean()))
    return out
res["sentence model (MiniLM, 22M)"]=dense("sentence-transformers/all-MiniLM-L6-v2")
res["sentence model (mpnet, 110M)"]=dense("sentence-transformers/all-mpnet-base-v2")
print(f"{'':32}"+"".join(f"{k:>24}" for k in SETS)); 
for k,v in res.items(): print(f"{k:32}"+"".join(f"{a:13.0f}% {b:8.0f}%" for a,b in v))
print("(right first, in the first three. Luck: 1%, 3%)")
