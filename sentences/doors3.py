"""
WHAT DOES A WHOLE SENTENCE LIGHT UP IN THE SMALL QWEN?

What:    The same test, with the words that Qwen 0.8B would say next.
Why:     Guy already had this one.
Expect:  Nothing was written down before it was run.
Result:  43% first, 73% in the first three. Better than any dictionary, and not as good as mpnet.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import llama_cpp
import sys; sys.path.insert(0,REPO+"/guy")
import guy as g
import doors2 as X, doors as D
from worlds import evenings as ev
from collections import Counter
gl=g.Glance(ev.USUAL)
out=[]
for A,Q in X.SETS.values():
    gl.meet(A+[q for _,q in Q])
    k=lambda s: Counter({x:1 for x in gl.K(s)})
    out.append(X.score([k(a) for a in A],[(i,k(q)) for i,q in Q]))
print("tiny Qwen, what the sentence lights up",out)
P=X.bag(X.P2)
def both(s):
    c=Counter({x:1 for x in gl.K(s)}); 
    for x in list(gl.K(s)): c.update({y:1 for _,y in D.U.get(x,[])[:3]})
    c.update({x:1 for x in P(s)}); return c
out=[X.score([both(a) for a in A],[(i,both(q)) for i,q in Q]) for A,Q in X.SETS.values()]
print("tiny Qwen + people",out)
