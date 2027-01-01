"""
WHAT HAPPENS WHEN EVERY WORD IS OPENED, AGAIN AND AGAIN?

What:    A word is replaced by what people say first when they hear it, and then those words too. Up to 400 times.
Why:     Is there a floor under the words?
Expect:  Nothing was written down before it was run.
Result:  No. Opened once, it shows what a thing does to you: wasp, sting, pain. Opened again and again, every word ends in the same place, mostly
         pairs of opposites: happy and sad, good and bad.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import numpy as np, doors2 as X, doors as D
from sentence_transformers import SentenceTransformer
V=sorted(D.U); ix={w:i for i,w in enumerate(V)}; n=len(V)
P=np.zeros((n,n))
for w,ts in D.U.items():
    for f,x in ts:
        if x in ix: P[ix[w],ix[x]]+=f
print("LINKS",(P>0).sum(),"words",n,"empty",(P.sum(1)==0).sum())
P/=np.maximum(P.sum(1,keepdims=True),1e-9)
m=SentenceTransformer("sentence-transformers/all-mpnet-base-v2",device="cpu"); E=m.encode(V,normalize_embeddings=True,batch_size=128).T
print("ONE WORD, opened again and again")
for w in ("wasp","burn","pan"):
    v=np.zeros(n); v[ix[w]]=1
    print(" ",w)
    for d in range(1,7): v=v@P; print("    ",d,"reached",(v>0).sum(),[V[j] for j in np.argsort(-v)[:10]])
for nm,(A,Q) in X.SETS.items():
    a=m.encode(A,normalize_embeddings=True)@E; q=m.encode([x for _,x in Q],normalize_embeddings=True)@E
    mu,sd=a.mean(0),a.std(0); g=np.array([i for i,_ in Q])
    def st(z):
        k=np.argsort(-(z-mu)/sd,1)[:,:40]; b=np.zeros_like(z); np.put_along_axis(b,k,1/40,1); return b
    va,vq=st(a),st(q)
    pick=[(41,"An insect got in"),(1,"grabbed something hot")] if nm[0]=="s" else [(1,"dark?")]
    ca,cq=va.copy(),vq.copy()
    for d in range(0,7):
        if d: va,vq=va@P,vq@P
        ca,cq=ca+va*(d>0),cq+vq*(d>0)
        def sc(a_,q_):
            b=a_.mean(0); r=lambda z:np.log((z+1e-5)/(b+1e-5)); r_=lambda z:np.sqrt(z)
            out=[]
            for f in (r_,lambda z:np.maximum(r(z),0)):
                x,y=f(a_),f(q_); x=x/np.linalg.norm(x,axis=1,keepdims=True); y=y/np.linalg.norm(y,axis=1,keepdims=True)
                o=np.argsort(-(y@x.T),1); out.append("%2.0f/%2.0f"%(100*(o[:,0]==g).mean(),100*(o[:,:3]==g[:,None]).any(1).mean()))
            return out
        print(f"{nm} opened {d}x: reached {(vq>0).sum(1).mean():.0f} words | as is {sc(va,vq)[0]} | usual cut off {sc(va,vq)[1]} | all levels kept, usual cut off {sc(ca,cq)[1]}")
        for i,_ in pick:
            v=vq[i]; b=va.mean(0); print("    ",repr(Q[i][1][:50]),"\n        as is:",[V[j] for j in np.argsort(-v)[:9]],"\n        cut:",[V[j] for j in np.argsort(-(v*np.log((v+1e-4)/(b+1e-4))))[:9]])

import numpy as np, doors as D
V=sorted(D.U); ix={w:i for i,w in enumerate(V)}; n=len(V); P=np.zeros((n,n))
for w,ts in D.U.items():
    for f,x in ts:
        if x in ix: P[ix[w],ix[x]]+=f
P/=P.sum(1,keepdims=True)
R={w:np.eye(n)[ix[w]] for w in ("wasp","burn","pan","algebra","kiss","lawyer")}
for d in range(1,401):
    for w in R: R[w]=R[w]@P
    if d in (10,30,100,400): 
        print(d); [print("   ",w,[V[j] for j in np.argsort(-v)[:12]]) for w,v in R.items()]
e=(R["wasp"]+R["wasp"]@P)/2; o=np.argsort(-e); print("END",[(V[j],round(100*e[j],1)) for j in o[:40]]); print("top 40 hold",round(100*e[o[:40]].sum()),"%; in the end",(e>1e-12).sum(),"words")
ind=np.array((P>0).sum(0)); print("most said",[V[j] for j in np.argsort(-ind)[:30]])
A=np.isfinite(P)&(P>0); r=np.zeros((n,),bool); r[ix["good"]]=1; k=0
while 1:
    new=r|(A[:,r].any(1)); k+=1
    print("steps to 'good' or fewer",k,round(100*new.mean()),"%",end="; ")
    if (new==r).all() or k>8: break
    r=new
r=np.zeros((n,),bool); r[[ix["good"],ix["bad"]]]=1; print()
for k in range(1,6): r=r|A[:,r].any(1); print("good or bad within",k,round(100*r.mean()),"%",end="; ")
for t in (["table","car"],["dog","cat"]):
    r=np.zeros((n,),bool); r[[ix[x] for x in t]]=1; print("\n",t,end=" ")
    for k in range(1,6): r=r|A[:,r].any(1); print(k,round(100*r.mean()),"%",end="; ")
