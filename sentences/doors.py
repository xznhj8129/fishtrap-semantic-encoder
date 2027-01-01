"""
DO DICTIONARIES HELP? Word by word.

What:    92 evenings are told twice, in other words. The words of each one are opened with a dictionary: WordNet, HowNet, or what people say first
         (USF). Does the second telling find the first?
Why:     The memory compares spelling. Cake and lasagna do not share a letter.
Expect:  What people say first would win (Claude, said out loud before).
Result:  That lost. Spelling 2% first, people 15%, WordNet 8%, HowNet 9%. Word by word hardly helps.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import sys,re,math,random,pickle,time
from collections import defaultdict,Counter
W=WORK+"/"
import nltk; nltk.data.path.insert(0,W+"nltk")
from nltk.corpus import wordnet as wn
sys.path.insert(0,REPO+"/guy")
from worlds import evenings as ev
A=[x[0] if isinstance(x,tuple) else x for x in ev.ONE+ev.NEW]; B=[x[0] if isinstance(x,tuple) else x for x in ev.ONE_AGAIN+ev.NEW_AGAIN]
assert len(A)==len(B)
STOP=set("i i'm im i've a an the is are am was were be been it it's its this that these those to of in on at for and or but my me you your he she we they his her our their there here so too very all some any no not n't don't can can't cannot could will won't would do does did has have had get got want wants need needs up out off over with from into as if by just more much really let us what who where when how one".split())
def words(s): 
    out=[]
    for w in re.findall(r"[a-z]+(?:'[a-z]+)?",s.lower()):
        if w in STOP: continue
        l=wn.morphy(w) or w
        out.append(l)
    return list(dict.fromkeys(out))
U=defaultdict(list)
for l in open(W+"u/free_association-master/free/free_association.txt",encoding='latin-1'):
    p=[x.strip() for x in l.split(',')]
    if len(p)>5 and p[0]!='CUE':
        try: U[p[0].lower()].append((float(p[5]),p[1].lower()))
        except ValueError: pass
BACK=defaultdict(set)
for c,ts in U.items():
    for _,x in ts: BACK[x].add(c)
H=pickle.load(open(W+"hn/HowNet_dict_complete","rb")); HN=defaultdict(set)
for v in H.values():
    HN[v['en_word'].lower()]|={m.split('|')[0] for m in re.findall(r'[{:=,]([A-Za-z][\w]*\|[^,:{}=]+)',v['Def'])}
def d_spell(w): return {w}
def d_people(w): return {w}|{x for _,x in U.get(w,[])}
def d_people2(w): return d_people(w)|BACK.get(w,set())
def d_wordnet(w):
    o={w}
    for s in wn.synsets(w): o|={s.name()}|{h.name() for h in s.hypernyms()}
    return o
def d_syn(w):
    o={w}
    for s in wn.synsets(w): o|=set(s.lemma_names())
    return o
def d_hownet(w): return {w}|{'~'+x for x in HN.get(w,())}
DOORS={"spelling":d_spell,"WordNet, same meaning":d_syn,"WordNet, one drawer up":d_wordnet,"HowNet":d_hownet,"people, what it brings":d_people,"people, both ways":d_people2,"people + same meaning":lambda w:d_people2(w)|d_syn(w)}
def run(door,mix=None):
    f=door
    if mix is not None:
        voc=sorted({w for s in A+B for w in words(s)}); sh=voc[:]; random.Random(mix).shuffle(sh); m=dict(zip(voc,sh)); f=lambda w:{w}|(door(m[w])-{m[w]})
    ea=[set().union(*map(f,words(s)),set()) for s in A]; eb=[set().union(*map(f,words(s)),set()) for s in B]
    n=Counter(x for e in ea for x in e)
    r=Counter()
    miss=[]
    for i,q in enumerate(eb):
        sc=[sum(math.log(len(A)/n[x]) for x in q&e) for e in ea]
        o=sorted(range(len(A)),key=lambda j:-sc[j]); best=sc[o[0]]
        if best<=0: r['nothing']+=1; miss.append((i,None)); continue
        top=[j for j in o if sc[j]>=best-1e-9]
        r['first']+= (i in top)/len(top); r['three']+= i in o[:3]
        if i!=o[0]: miss.append((i,o[0]))
    return r,miss
if __name__=="__main__":
    N=len(A); print(N,"pairs")
    print(f"{'door':28}{'right first':>12}{'in first 3':>11}{'nothing':>9}{'mixed-up words':>16}")
    for k,f in DOORS.items():
        r,m=run(f); c=sum(run(f,s)[0]['first'] for s in range(5))/5
        print(f"{k:28}{100*r['first']/N:11.0f}%{100*r['three']/N:10.0f}%{r['nothing']:9}{100*c/N:15.0f}%")
