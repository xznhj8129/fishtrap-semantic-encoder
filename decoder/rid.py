"""
RIDDLES

What:    The sock is to the foot as the glove is to the... 22 of them, for Qwen and for mpnet.
Why:     A model that talks can be asked.
Expect:  Nothing was written down before it was run.
Result:  First: Qwen 11 of 21, mpnet with foot - sock + glove 7, the nearest word 3. One riddle has no known answer.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import llama_cpp
import sys,numpy as np; sys.path.insert(0,REPO+"/guy")
import guy as g, doors as D
R=[("sock","foot","glove","hand"),("sock","foot","condom","penis"),("crab","fish","policeman",None),("puppy","dog","kitten","cat"),("bird","nest","bee","hive"),("cow","milk","chicken","egg"),("thermometer","temperature","clock","time"),
("fish","water","bird","air"),("doctor","hospital","teacher","school"),("knife","cut","pen","write"),("hat","head","shoe","foot"),("engine","car","heart","body"),("king","crown","soldier","helmet"),("hungry","eat","tired","sleep"),
("wasp","sting","dog","bite"),("lock","key","question","answer"),("car","road","train","track"),("pilot","plane","captain","ship"),("smoke","fire","tears","sadness"),("oven","hot","freezer","cold"),("mitt","pan","umbrella","rain"),("wheel","car","leg","body")]
q=g.awake("Qwen3.5-0.8B-Q8_0"); can=np.flatnonzero(q.is_word); W=[q.pieces[c][1:].lower() for c in can]
full=[f"The {a} is to the {b} as the {c} is to the" for a,b,c,_ in R]; base=[f"The {c} is to the" for *_,c,_ in R]
def look(s): return np.asarray(q.look_all(s,can)).reshape(len(s),-1)
f,b0=look(full),look(base)
from sentence_transformers import SentenceTransformer
m=SentenceTransformer("sentence-transformers/all-mpnet-base-v2",device="cpu"); V=sorted(w for w in D.U if len(w)>2); E=m.encode(V,normalize_embeddings=True,batch_size=128)
def top(z,V,no,k=5):
    o=[]
    for j in np.argsort(-z):
        if V[j] not in no and V[j] not in o: o.append(V[j])
        if len(o)==k: return o
s=[0]*4; s3=[0]*4; n=0
for i,(a,b,c,x) in enumerate(R):
    va,vb,vc=m.encode([a,b,c],normalize_embeddings=True); no={a,b,c}-{x}
    T=[top(f[i],W,no),top(f[i]-b0[i],W,no),top(E@(vb-va+vc),V,no),top(E@vc,V,no)]
    if x:
        n+=1
        for k in range(4): s[k]+=T[k][0]==x; s3[k]+=x in T[k][:3]
    print(f"{a}:{b} = {c}:? ({x})\n   Qwen {T[0]}\n   Qwen, minus the riddle-less {T[1]}\n   mpnet arithmetic {T[2]}\n   mpnet, just near {T[3]}")
print("of",n,"first",s,"in three",s3)
