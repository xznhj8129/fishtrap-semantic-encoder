"""
TWO MODELS ADDED UP

What:    The scores of mpnet and Qwen are added, for the troubles and for the riddles.
Why:     To see whether two models together know more than one.
Expect:  Nothing was written down before it was run.
Result:  For finding, it gains nothing. For the riddles: 14 of 21, instead of 11 and 7.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import llama_cpp
import sys,numpy as np; sys.path.insert(0,REPO+"/guy")
import guy as g, doors2 as X, doors as D
from worlds import evenings as ev
gl=g.Glance(ev.USUAL)
from sentence_transformers import SentenceTransformer
m=SentenceTransformer("sentence-transformers/all-mpnet-base-v2",device="cpu")
nz=lambda x:x/np.linalg.norm(x,axis=1,keepdims=True); z=lambda s:(s-s.mean(1,keepdims=True))/s.std(1,keepdims=True)
def sc(s,gd):
    o=np.argsort(-s,1); return "%3.0f / %3.0f"%(100*(o[:,0]==gd).mean(),100*(o[:,:3]==gd[:,None]).any(1).mean())
for nm,(A,Q) in X.SETS.items():
    qs=[x for _,x in Q]; gd=np.array([i for i,_ in Q])
    v=lambda L:(gl.look(gl.OPEN,L)-gl.usual[1]).mean(1)
    a,b=v(A),v(qs); mu=a.mean(0); sq=nz(b-mu)@nz(a-mu).T
    ea,eb=m.encode(A,normalize_embeddings=True),m.encode(qs,normalize_embeddings=True); sm=eb@ea.T
    print("SET",nm); print("  mpnet",sc(sm,gd)); print("  Qwen ",sc(sq,gd))
    for w in (.25,.5,1,2): print(f"  mpnet + {w} Qwen",sc(z(sm)+w*z(sq),gd))
    top=np.argsort(-sm,1)[:,:5]; r=np.full(sm.shape,-1e9); np.put_along_axis(r,top,np.take_along_axis(sq,top,1),1); print("  mpnet picks five, Qwen chooses",sc(r,gd))
    fm=np.argmax(sm,1)==gd; fq=np.argmax(sq,1)==gd; print("  both right",(fm&fq).sum(),"only mpnet",(fm&~fq).sum(),"only Qwen",(fq&~fm).sum(),"neither",(~fm&~fq).sum())
    n=len(A); rng=np.random.default_rng(0); p=[z(sm)+z(sq)[rng.permutation(len(qs))] for _ in range(5)]; print("  mpnet + somebody else's Qwen",[sc(x,gd) for x in p][:2])
src=open(code("rid.py")).read(); ns={}; exec(src[src.index("R=["):src.index("q=g.awake")],ns); R=ns["R"]
can=gl.can; W=[gl.qwen.pieces[c][1:].lower() for c in can]
f=np.asarray(gl.qwen.look_all([f"The {a} is to the {b} as the {c} is to the" for a,b,c,_ in R],can)).reshape(len(R),-1)
V=[w for w in sorted(D.U) if len(w)>2 and w in gl.at]; E=m.encode(V,normalize_embeddings=True,batch_size=128); ix=[gl.at[w] for w in V]
f=f[:,ix]; t=[[0,0] for _ in range(3)]; n=0
for i,(a,b,c,x) in enumerate(R):
    va,vb,vc=m.encode([a,b,c],normalize_embeddings=True); e=E@(vb-va+vc); zz=lambda y:(y-y.mean())/y.std()
    out=[]
    for k,s in enumerate((f[i],e,zz(f[i])+zz(e))):
        o=[V[j] for j in np.argsort(-s) if V[j] not in {a,b,c}-{x}][:4]; out.append(o)
        if x: t[k][0]+=o[0]==x; t[k][1]+=x in o[:3]
    n+=bool(x); print("RID",c,x,out[2])
print("RIDDLES same words for both, of",n,"answer in list",sum(r[3] in V for r in R if r[3]),"Qwen",t[0],"mpnet",t[1],"smashed",t[2])
