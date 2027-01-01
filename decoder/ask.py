"""
WHAT CAME, AND WHAT WENT?

What:    Qwen gets two sentences, yesterday and today, and then the same with the two swapped. One is taken off the other.
Why:     This is the difference of the sheet (1.6), out of plain sentences.
Expect:  Nothing was written down before it was run.
Result:  Five of six pairs make sense: a mitt instead of a burn gives protect, shields. All six were written by Claude.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import llama_cpp
import sys,numpy as np; sys.path.insert(0,REPO+"/guy")
import guy as g
q=g.awake("Qwen3.5-0.8B-Q8_0"); can=np.flatnonzero(q.is_word); W=[q.pieces[c][1:] for c in can]
look=lambda s:np.asarray(q.look_all(s,can)).reshape(len(s),-1)
def show(z,k=7): return [W[j] for j in np.argsort(-z)[:k]]
S=["A fish lives in the","A fish is caught with a","A fish is eaten by a","A fish is covered with","A fish out of water will","He was hungry, so the fish was","The fish had been in the car for a week, so it","I never used Lean, the proof assistant. Lean is a kind of","The meat is lean. Lean means it has little","The crab is to the fish as the policeman is to the","A crab hides from the fish. A thief hides from the"]
for s,z in zip(S,look(S)): print(s,"->",show(z))
P=[("There's a wasp buzzing around the room.","An insect got in and is bothering everyone."),("There's a wasp buzzing around the room.","There's a wasp buzzing around the baby."),("I took the hot pan with a dry towel.","I took the hot pan with a wet towel."),("The kids want a snack.","The dog wants a snack."),("He picked up the pan and burned his hand.","He picked up the pan with a mitt."),("I rode my motorcycle to work.","I rode my motorcycle to work in the snow.")]
T="Yesterday: {} Today: {} The difference is that today there is"; T0="Yesterday: {} Today: {} The difference is that today there is"
f=look([T.format(a,b) for a,b in P]); r=look([T.format(b,a) for a,b in P]); same=look([T.format(b,b) for a,b in P]); same_a=look([T.format(a,a) for a,b in P])
for (a,b),x,y,s,sa in zip(P,f,r,same,same_a): print("\n",a,"|",b,"\n   asked:",show(x),"\n   what is new (today against yesterday):",show(x-y),"\n   against no change:",show(x-s),"\n   what is gone:",show(y-x))
