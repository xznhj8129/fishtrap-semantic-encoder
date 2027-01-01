"""
POINTS FOR THE LAB

What:    mpnet reads 18,000 single words and all troubles. lab.py learns from the words how to go from its map to the one of Qwen.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import json,numpy as np, doors2 as X, doors as D
from doors import wn
from sentence_transformers import SentenceTransformer
w=json.load(open("qwords.json")); w=[x for x in w if x in D.U or wn.synsets(x)]
Z=["I just burned my finger on the pan.","There's a wasp buzzing around the room.","My mouth is like a desert.","The hot pan and a wet towel.","A soldier wears a peace sign on his vest and born to kill on his helmet.","My friend just came in dripping wet.","I can't see a thing","Please don't use brute force. I have never used Lean seriously, but it sounds bad."]
A,Q=X.SETS["strangers, 120"]; sents=A+[x for _,x in Q]+Z; toks=sorted({t for s in sents for t in D.re.findall(r"[a-z']+",s.lower())})
m=SentenceTransformer("sentence-transformers/all-mpnet-base-v2",device="cuda:0"); e=lambda x:m.encode(x,normalize_embeddings=True,batch_size=256)
np.savez("enc.npz",w=e(w),s=e(sents),t=e(toks)); json.dump({"w":w,"s":sents,"t":toks,"gd":[i for i,_ in Q],"n":len(A)},open("enc.json","w")); print(len(w),len(sents),len(toks))
