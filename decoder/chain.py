"""
ONE AFTER THE OTHER

What:    mpnet finds the closest sentence, and Qwen says what came and what went.
Why:     Something that I have, and one new thing.
Expect:  Nothing was written down before it was run.
Result:  About 7 of 12 make sense, judged by Claude. It does not notice when the closest one is wrong.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import llama_cpp
import sys,random,numpy as np; sys.path.insert(0,REPO+"/guy")
import guy as g, doors2 as X
from worlds import evenings as ev
q=g.awake("Qwen3.5-0.8B-Q8_0"); can=np.flatnonzero(q.is_word); W=[q.pieces[c][1:] for c in can]
look=lambda s:np.asarray(q.look_all(s,can)).reshape(len(s),-1)
from sentence_transformers import SentenceTransformer
m=SentenceTransformer("sentence-transformers/all-mpnet-base-v2",device="cpu")
A,Q=X.SETS["strangers, 120"]; qs=[x for _,x in Q]; gd=np.array([i for i,_ in Q])
s=m.encode(qs,normalize_embeddings=True)@m.encode(A,normalize_embeddings=True).T; o=np.argsort(-s,1); ok=o[:,0]==gd
T="Yesterday: {} Today: {} The difference is that today there is"
f=look([T.format(A[o[i,0]],x) for i,x in enumerate(qs)])-look([T.format(x,A[o[i,0]]) for i,x in enumerate(qs)])
size=np.linalg.norm(f-f.mean(0),axis=1); marg=s[np.arange(len(qs)),o[:,0]]-s[np.arange(len(qs)),o[:,1]]
def auc(v): 
    p,n=v[ok],v[~ok]; return (p[:,None]>n).mean()+.5*(p[:,None]==n).mean()
zz=lambda y:(y-y.mean())/y.std()
print("AUC right-or-wrong: closeness %.2f, lead over the second %.2f, small difference (Qwen) %.2f, lead+small %.2f"%(auc(s.max(1)),auc(marg),auc(-size),auc(zz(marg)-zz(size))))
f0=f-f.mean(0); show=lambda z:[W[j] for j in np.argsort(-z)[:7]]
random.seed(3)
for i in random.sample(range(len(qs)),12): print("\nEX",qs[i],"\nEX   closest:",A[o[i,0]],"" if ok[i] else "  [meant: "+A[gd[i]]+"]","\nEX   came:",show(f0[i]),"\nEX   went:",show(-f0[i]))
