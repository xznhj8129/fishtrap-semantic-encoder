"""
CAN A SENTENCE BECOME A LIST OF ORDINARY WORDS?

What:    Each sentence becomes the 5 to 160 words that are the closest to it. Then the Lean engine, and not the model, says which trouble is most like
         it.
Why:     The engine needs lists of things that are there or not. A place on a map is not a list.
Expect:  Nothing was written down before it was run.
Result:  With 40 words, the engine keeps 13 of 120 troubles, and the right one is still there in 90%.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import json,subprocess,numpy as np
import doors2 as X, doors as D
from sentence_transformers import SentenceTransformer
BIN=REPO+"/lean/.lake/build/bin/association"
V=sorted(w for w in D.U if len(w)>2)
m=SentenceTransformer("sentence-transformers/all-mpnet-base-v2",device="cpu")
E=m.encode(V,normalize_embeddings=True,batch_size=128)
def engine(A,Q):
    qs="\n".join(json.dumps({"like":q,"things":A}) for _,q in Q)+"\n"
    r=subprocess.run([BIN],input='{"outcomes":["good"]}\n'+qs,capture_output=True,text=True,check=True).stdout.splitlines()[1:]
    s=n=one=three=0
    for (i,q),l in zip(Q,r):
        b=json.loads(l)["most_like"]; s+=i in b; n+=len(b)
        c=np.array([len(set(q)&set(a)) for a in A]); o=np.argsort(-c,kind="stable"); t=np.flatnonzero(c==c.max()); one+=(i in t)/len(t); three+=i in o[:3]
    N=len(Q); return f"engine keeps the right one {100*s/N:3.0f}%, leaves {n/N:4.1f} | most in common: first {100*one/N:3.0f}%, three {100*three/N:3.0f}%"
for nm,(A,Q) in X.SETS.items():
    a=m.encode(A,normalize_embeddings=True)@E.T; q=m.encode([x for _,x in Q],normalize_embeddings=True)@E.T
    mu,sd=a.mean(0),a.std(0); a,q=(a-mu)/sd,(q-mu)/sd
    print(nm,len(A))
    for k in (5,10,20,40,80,160):
        t=lambda z:[V[j] for j in np.argsort(-z)[:k]]
        print(f"  {k:3} words:",engine([t(z) for z in a],[(i,t(z)) for (i,_),z in zip(Q,q)]),flush=True)
