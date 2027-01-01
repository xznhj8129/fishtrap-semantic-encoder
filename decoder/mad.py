"""
CONTROLS, SUBTRACTING, AND WRITING

What:    The point of another sentence, the average point, one sentence minus another, and what Qwen writes when it gets nothing but a point.
Why:     The 67% could come from any point at the end. And can it talk?
Expect:  Nothing was written down before it was run.
Result:  Another point: 2%. Subtracting works for words, and not for sentences. From the point of a soldier with a peace sign it wrote: The first time
         I saw a person wearing a uniform. From two others it only wrote lists of numbers.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
from lab import *
import lab, sys
n=J["n"]; gd=np.array(J["gd"]); q=len(gd); lab.LB=0
def score(f):
    Z=np.array([run(f(i))[ids] for i in range(n+q)]); a=Z[:n]; mu=a.mean(0); s=u(Z[n:]-mu)@u(a-mu).T; o=np.argsort(-s,1); return "%3.0f / %3.0f"%(100*(o[:,0]==gd).mean(),100*(o[:,:3]==gd[:,None]).any(1).mean()),mu
pm=rng.permutation(n+q); txt=lambda i:W[tok(J["s"][i])]
print("MAD text, then the average point (empty)",score(lambda i:np.concatenate([txt(i),mt[None]]))[0],flush=True)
print("MAD text, then somebody else's point",score(lambda i:np.concatenate([txt(i),one(pm[i])]))[0],flush=True)
r,mu=score(lambda i:np.concatenate([txt(i),one(i)])); print("MAD text, then its own point",r,flush=True)
pt=lambda v,k=1.0:(mt+size*k*u(v))[None]
near=lambda v,k=7:[J["w"][j] for j in np.argsort(-(Cn@u(v)))[:k]]
P0=np.mean([run(one(i))[ids] for i in range(n)],0)
say=lambda v:[J["w"][j] for j in np.argsort(-(run(pt(v))[ids]-P0))[:8]]
A=J["s"][:n]; 
def find(x): return J["s"].index(x)
PAIR=[("My friend just came in dripping wet.","A guest arrived soaked to the skin."),("The children are hungry and I need to feed them now.","The kids want a snack and dinner is still ten minutes away."),("I'm in a gloomy mood and want cheering up.","I feel really down today."),("An insect got in and is bothering everyone.","There's a wasp buzzing around the room."),("I nicked my hand and it's bleeding.","I sliced my finger while chopping."),("The little one is asking for her favourite tale.","My daughter wants me to read her a story.")]
print("\nMAD SUBTRACT two sentences")
for a,b in PAIR:
    d=sd[find(a)]-sd[find(b)]; print("MAD ",a,"-",b,"\nMAD    came: lands by",near(d),"| Qwen lights",say(d),"\nMAD    went: lands by",near(-d),"| Qwen lights",say(-d),flush=True)
wd=dict(zip(J["w"],dirs(N["w"])))
print("\nMAD WORDS as points")
for t,v in {"towel - dry + wet":wd["towel"]-wd["dry"]+wd["wet"],"peace + war":wd["peace"]+wd["war"],"peace - war":wd["peace"]-wd["war"],"good + bad":wd["good"]+wd["bad"],"good - bad":wd["good"]-wd["bad"],"hot - cold":wd["hot"]-wd["cold"],"glove - hand + foot":wd["glove"]-wd["hand"]+wd["foot"],"policeman - crab + fish":wd["policeman"]-wd["crab"]+wd["fish"]}.items(): print("MAD ",t,"-> lands by",near(v),"| Qwen lights",say(v),flush=True)
print("\nMAD QWEN WRITES, with only a point")
for x in ["I just burned my finger on the pan.","My friend just came in dripping wet.","A soldier wears a peace sign on his vest and born to kill on his helmet."]: print("MAD ",x,"->",repr(write([one(find(x))[0:1],"."],30)),flush=True)
