"""
SEEN TOGETHER, THEY ARE TWO (sheet 1.7)

What:    Fields grow together into things, with the rule that two fields of one message are never the same thing, and without it (python things.py
         notogether).
Why:     Without a no, latitude and longitude end up in one drawer.
Expect:  Nothing was written down before it was run.
Result:  When it puts two together, it is right in 53% with the rule, and in 20% without it.
Again:   Without the letters <|endoftext|> that were read after every text by mistake: 51% and 18%.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
from switch import *
import sys as _s
TOGETHER=("notogether" not in _s.argv)
use=("line","ins","kind"); n=len(G); PS=("MAV","MSP","CoT"); T=torch.zeros(n,n,device=CARD)
for a in PS:
    for b in PS:
        F,_=build(a,b,("line","ins"),0); ia=torch.tensor(I[a],device=CARD); ib=torch.tensor(I[b],device=CARD)
        F=F/2
        T[ia[:,None],ib[None]]=F
T=(T+T.T)/2; k_=torch.tensor(np.unique(K,return_inverse=True)[1],device=CARD); unk=torch.tensor(K=="",device=CARD); clash=(k_[:,None]!=k_[None])&~unk[:,None]&~unk[None]
soft={"enum","bitmask","count","bool",""}; T=torch.where(clash,T-3,T)
msgid=torch.tensor([mi[g[0],g[1]] for g in G],device=CARD); tog=(msgid[:,None]==msgid[None])
same=torch.tensor(np.array([[hum(g[2])] for g in G])[:,0][:,None]==np.array([[hum(g[2])] for g in G])[:,0][None],device=CARD)   # the same field asked and answered is one
no=(tog&~same) if TOGETHER else torch.zeros_like(tog); no.fill_diagonal_(True)
def grow(stop):
    A=T.clone(); A[no]=-99; size=torch.ones(n,device=CARD); live=torch.ones(n,dtype=torch.bool,device=CARD); mem=[[i] for i in range(n)]; best,arg=A.max(1)
    cuts={}; st=sorted(stop,reverse=True)
    while st:
        i=int(best.argmax()); v=float(best[i]); j=int(arg[i])
        while st and v<st[0]: cuts[st.pop(0)]=[list(m) for m,l in zip(mem,live.tolist()) if l]
        if not st: break
        bad=(A[i]<=-90)|(A[j]<=-90); r=(A[i]*size[i]+A[j]*size[j])/(size[i]+size[j]); r[bad]=-99; r[i]=-99; r[j]=-99
        A[i]=r; A[:,i]=r; A[j]=-99; A[:,j]=-99; size[i]+=size[j]; live[j]=False; mem[i]+=mem[j]; mem[j]=[]; best[j]=-99
        best[i],arg[i]=A[i].max(0); up=r>best; best[up]=r[up]; arg[up]=i; redo=(live&((arg==j)|((arg==i)&(r<best)))).nonzero().flatten()
        if len(redo): b,a=A[redo].max(1); best[redo]=b; arg[redo]=a
    return cuts
C=grow([4,3.5,3,2.5,2,1.5,1.0]); 
# the judge: INAV writes these from one variable. Is that one thing here too, and are two variables two things?
var=defaultdict(set)
for k,(ex,_) in KEY.items(): var[ex.split()[0]]|={at[k]}|{at[x] for x in ex.split()}
vs=[]; 
for s_ in var.values():
    for t in vs:
        if t&s_: t|=s_; break
    else: vs.append(set(s_))
lab={i:v for v,s_ in enumerate(vs) for i in s_}; ix=list(lab)
print("UNI",n,"fields. The judge knows",len(vs),"things in",len(ix),"of them")
for t,c in C.items():
    w={i:q for q,m in enumerate(c) for i in m}; tp=fp=fn=0
    for a in range(len(ix)):
        for b in range(a):
            i,j=ix[a],ix[b]; s1=lab[i]==lab[j]; s2=w[i]==w[j]; tp+=s1&s2; fp+=s2&(not s1); fn+=s1&(not s2)
    al=[m for m in c if {G[i][0] for i in m}==set(PS)]; tw=[m for m in c if {G[i][0] for i in m}>={"MAV","MSP"}]
    print("UNI stop %.1f: %4d things, %3d in MSP and MAVLink, %2d in all three | judge: put together and right %.0f%%, found %.0f%%"%(t,len(c),len(tw),len(al),100*tp/max(1,tp+fp),100*tp/(tp+fn)))
torch.save(C,SCR/("things.pt" if TOGETHER else "things0.pt"))
