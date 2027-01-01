"""
FOURTEEN WAYS TO PUT A MEANING INTO QWEN

What:    A whole sentence becomes one point, and is fed in alone, after the text, before it, multiplied, wound into it, and more.
Why:     To see what the model does with a place on the map in many different positions.
Expect:  Nothing was written down before it was run.
Result:  In the first three: the text 45%, the point alone 56%, the text and then its point 67%. The rest is worse. 78% of the words that the map
         never saw land exactly on themselves.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
from fork import *
import json
J=json.load(open("enc.json")); N=np.load("enc.npz"); at={PIECE[i][1:]:i for i in WORD}
ids=np.array([at[x] for x in J["w"]]); S=N["w"].astype(np.float64); T=W[ids].astype(np.float64); ms,mt=S.mean(0),T.mean(0)
rng=np.random.default_rng(0); p=rng.permutation(len(ids)); te,tr=p[:1000],p[1000:]
fit=lambda I,lam=10:np.linalg.solve((S[I]-ms).T@(S[I]-ms)+lam*np.eye(S.shape[1]),(S[I]-ms).T@(T[I]-mt))
C=T-mt; size=np.linalg.norm(C,axis=1).mean(); Cn=C/np.linalg.norm(C,axis=1,keepdims=True); u=lambda x:x/np.linalg.norm(x,axis=-1,keepdims=True)
r=u((S[te]-ms)@fit(tr))@Cn.T; g=r[np.arange(1000),te]; k=(r>g[:,None]).sum(1); print("MAP a word it never saw lands on itself %.0f%%, in the first ten %.0f%%, of %d words"%(100*(k==0).mean(),100*(k<10).mean(),len(ids)))
B=fit(np.arange(len(ids))); dirs=lambda e:u((np.atleast_2d(e)-ms)@B)
SV=N["s"]; sd=dirs(SV); tv=dict(zip(J["t"],dirs(N["t"])))
sim=SV@N["w"].T; sim=(sim-sim[:J["n"]].mean(0))/sim[:J["n"]].std(0)
def forty(i,k=40): j=np.argsort(-sim[i])[:k]; return j,sim[i][j]
one=lambda i:(mt+size*sd[i])[None]
def conv(a,b): return np.fft.irfft(np.fft.rfft(a,axis=-1)*np.fft.rfft(b),n=1024,axis=-1)
def tint(i,a): return W[tok(J["s"][i])]+a*size*sd[i]
def mult(i,a): return W[tok(J["s"][i])]*(1+a*sd[i]*32)
def bind(i):
    w=W[tok(J["s"][i])]; return mt+size*u(conv(w-mt,sd[i]))
def list40(i,k=40): j,_=forty(i,k); return T[j]
def soup(i,k=40): j,v=forty(i,k); return (mt+size*u((v[:,None]*C[j]).sum(0)))[None]
def words(i): 
    import re; return np.array([mt+size*tv[t] for t in re.findall(r"[a-z']+",J["s"][i].lower())])
def loop(i,n=3,a=.5):
    E=W[tok(J["s"][i])].astype(np.float64); base=E
    for _ in range(n):
        z=run(E)[ids]-LB; j=np.argsort(-z)[:20]; E=base+a*size*u(C[j].sum(0))
    return E
MON={"the text, nothing done to it":lambda i:W[tok(J["s"][i])],"one point, no text":one,"point, then text":lambda i:np.concatenate([one(i),W[tok(J["s"][i])]]),"text, then point":lambda i:np.concatenate([W[tok(J["s"][i])],one(i)]),
 "every word as mpnet's point":words,"forty words, no text":list40,"forty words melted into one":soup,"text, then the forty melted":lambda i:np.concatenate([W[tok(J["s"][i])],soup(i)]),"text tinted a little (+0.3)":lambda i:tint(i,.3),"text tinted hard (+1)":lambda i:tint(i,1),
 "text times the point, 0.3":lambda i:mult(i,.3),"text times the point, 1":lambda i:mult(i,1),"wound into each other (convolution)":bind,"its own light fed back, 3 times":loop}
if __name__=="__main__":
    n=J["n"]; gd=np.array(J["gd"]); q=len(gd); LB=np.mean([run(W[tok(J["s"][i])])[ids] for i in range(n)],0)
    print("mpnet alone 62 / 86",flush=True)
    for nm,f in MON.items():
        Z=np.array([run(f(i))[ids] for i in range(n+q+8)]); a=Z[:n]; mu=a.mean(0); s=u(Z[n:n+q]-mu)@u(a-mu).T; o=np.argsort(-s,1)
        print("\nMON %-38s %3.0f / %3.0f"%(nm,100*(o[:,0]==gd).mean(),100*(o[:,:3]==gd[:,None]).any(1).mean()))
        for x in (0,2,5,7): print("    ",J["s"][n+q+x][:52],"->",[J["w"][j] for j in np.argsort(-(Z[n+q+x]-mu))[:8]],flush=True)
