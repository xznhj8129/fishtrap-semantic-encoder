"""
WHICH READER IS THE BEST?

What:    The same test for Qwen3-Embedding (0.6B), and six French sentences.
Why:     The encoder needs one reader, and it should also know French.
Expect:  Nothing was written down before it was run.
Result:  The best one: 94% in the first three, mpnet 86%. It is now the reader of the encoder. Without the letters <|endoftext|>, that were
         read after every text by mistake: 92%.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
# the small Qwen embedding model: is it a better door, does it read French, and does it fit in the socket?
import json, numpy as np, sys, re
J=json.load(open("enc.json")); u=lambda x:x/np.linalg.norm(x,axis=-1,keepdims=True)
from encoder import points; enc=lambda xs: points(xs).cpu().numpy()
s=enc(J["s"]); n=J["n"]; gd=np.array(J["gd"]); q=len(gd)
def sc(a,b): o=np.argsort(-(b@a.T),1); return "%.0f / %.0f"%(100*(o[:,0]==gd).mean(),100*(o[:,:3]==gd[:,None]).any(1).mean())
mu=s[:n].mean(0); print("EMB Qwen3-Embedding 0.6B alone, strangers",sc(s[:n],s[n:n+q]),"| centre taken off",sc(u(s[:n]-mu),u(s[n:n+q]-mu)))
z=np.load("enc.npz")["s"]; print("EMB mpnet",sc(z[:n],z[n:n+q]),"| both side by side",sc(np.hstack([z,s])[:n],np.hstack([z,s])[n:n+q]))
FR=["Je trouve plus mon tournevis","Mon ami vient d'arriver trempé de la tête aux pieds.","Y'a une guêpe dans la cuisine.","Je me suis brûlé le doigt sur la poêle.","Les enfants ont faim pis le souper est pas prêt.","J'ai la bouche sèche comme un désert."]
f=enc(FR); 
for x,v in zip(FR,f): print("EMB",x,"->",[J["s"][j] for j in np.argsort(-(u(s[:n]-mu)@u(v-mu)))[:2]])

