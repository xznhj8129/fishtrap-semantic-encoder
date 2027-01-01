"""
DOES WHO COME OUT IN FRONT? (i+j)(o+u), sheet 1.3

What:    30 sentences with I and with he, in five kinds: pain, pleasure, neutral, possession, desire. Is the step from me to him the same in all five?
         The second half has the controls. Also: may a text have as many boxes as it needs?
Why:     If a part can be taken out of one thing and used in another, it is more than a drawer.
Expect:  Nothing was written down before it was run.
Result:  Yes: 0.82 the same, and 0.01 when me and him are mixed up. 58 of 60 right. It is not special to who: yesterday does the same (0.83). With
         always 8 boxes, something new pushes 38% of the old ones out, and with a free number 28%.
Again:   Without the letters <|endoftext|> that were read after every text by mistake: 0.87, 58 of 60, yesterday 0.81, 32% and 24%.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import sys; sys.path.insert(0,ENCODER)
from everyday import *
import itertools, contextlib, io
T={ # me | him, English then French
"pain":[("I was bitten by a dog.","He was bitten by a dog."),("I broke my leg.","He broke his leg."),("I burned my hand on the stove.","He burned his hand on the stove."),("I was robbed last night.","He was robbed last night."),("I lost everything in the fire.","He lost everything in the fire."),("I fell down the stairs.","He fell down the stairs.")],
"pleasure":[("I won a prize.","He won a prize."),("I had a wonderful evening.","He had a wonderful evening."),("I got the job.","He got the job."),("I love this song.","He loves this song."),("I ate a delicious cake.","He ate a delicious cake."),("I kissed the girl of my dreams.","He kissed the girl of his dreams.")],
"neutral":[("I opened the door.","He opened the door."),("I took the bus.","He took the bus."),("I am reading a newspaper.","He is reading a newspaper."),("I live near the station.","He lives near the station."),("I put the box on the table.","He put the box on the table."),("I work on Mondays.","He works on Mondays.")],
"possession":[("My bicycle is red.","His bicycle is red."),("This is my house.","This is his house."),("My car is old.","His car is old."),("Those are my shoes.","Those are his shoes."),("My dog is asleep.","His dog is asleep."),("That hat is mine.","That hat is his.")],
"desire":[("I want water.","He wants water."),("I would like to go home.","He would like to go home."),("I need a new coat.","He needs a new coat."),("I hope to see Paris.","He hopes to see Paris."),("I want to sleep.","He wants to sleep."),("I am dying for a coffee.","He is dying for a coffee.")]}
F=[("Je me suis cassé la jambe.","Il s'est cassé la jambe."),("J'ai gagné un prix.","Il a gagné un prix."),("J'ai ouvert la porte.","Il a ouvert la porte."),("Mon vélo est rouge.","Son vélo est rouge."),("Je veux de l'eau.","Il veut de l'eau."),("J'ai été mordu par un chien.","Il a été mordu par un chien.")]
N=[("Ouch! Let go, that hurts!","The poor man screamed in pain."),("Hey! Over here! Help!","Somebody was calling for help."),("Thank you so much, what a lovely surprise!","The winner thanked everybody."),("Where did the keys go? They were right here.","Tom was looking for the keys."),("So thirsty... is there any water left?","The old man asked for some water."),("Good night, see you tomorrow.","Mary said good night and left.")]
kept=torch.load(HERE/"boxes.pt",map_location=CARD); x,usual=kept["x"],kept["usual"]
flat=[s for r in T.values() for p in r for s in p]; more=[s for p in F+N for s in p]
ADD=[("I took the pan.","I took the hot pan.","I took the hot pan with a towel.","I took the hot pan with a wet towel."),("A dog ran.","A black dog ran.","A black dog ran across the street.","A black dog ran across the street in the rain."),("She read a book.","She read an old book.","She read an old book to the children.","She read an old book to the children in the garden."),("He drove to work.","He drove to work in the snow.","He drove to work in the snow without a coat.","Yesterday he drove to work in the snow without a coat."),("We ate cake.","We ate chocolate cake.","We ate chocolate cake at the beach.","We ate chocolate cake at the beach with our friends.")]
p=normalize(points(flat+more+[s for a in ADD for s in a])-usual); A=p[:len(flat)].reshape(5,6,2,-1); B=p[len(flat):len(flat)+len(more)].reshape(12,2,-1); C=p[-20:].reshape(5,4,-1)
D=A[:,:,1]-A[:,:,0]  # him minus me
r=normalize(D.mean(1)); print("WHO direction him-me of each row against the others (1 is the same direction):"); print("WHO   ",[[round(v,2) for v in q] for q in (r@r.T).tolist()])
off=(r@r.T)[~torch.eye(5,dtype=bool,device=CARD)].mean().item(); rnd=[]
g=torch.Generator().manual_seed(0)
for _ in range(200):
    s=torch.where(torch.rand(5,6,1,generator=g)<.5,-1.,1.).to(CARD); q=normalize((D*s).mean(1)); rnd.append((q@q.T)[~torch.eye(5,dtype=bool,device=CARD)].mean().item())
print("WHO average %.2f. If me and him are swapped at random: %.2f, at most %.2f"%(off,sum(rnd)/200,max(rnd)))
print("WHO learned on four rows, asked on the fifth:")
for k,name in enumerate(T):
    d=normalize(D[[i for i in range(5) if i!=k]].mean((0,1)),dim=0); cut=torch.cat([A[i].reshape(-1,A.shape[-1]) for i in range(5) if i!=k])@d; m=cut.median()
    all_=A[:,:,1].reshape(-1,A.shape[-1]); moved=A[k,:,0]+D[[i for i in range(5) if i!=k]].mean((0,1)); hit=(normalize(moved)@normalize(p[:len(flat)]).T); hit[torch.arange(6),torch.tensor([flat.index(T[name][j][0]) for j in range(6)],device=CARD)]=-9
    print("WHO    %-11s right who %2d of 12 | me sentence + the direction lands on its own him sentence %d of 6"%(name,((A[k,:,1]@d>m).sum()+(A[k,:,0]@d<m).sum()).item(),(hit.argmax(1).cpu()==torch.tensor([flat.index(T[name][j][1]) for j in range(6)])).sum().item()))
d=normalize(D.mean((0,1)),dim=0); s=B@d; print("WHO English direction, asked in French: pair the right way round %d of 6; without any I or he: %d of 6"%((s[:6,1]>s[:6,0]).sum(),(s[6:,1]>s[6:,0]).sum()))
def boxes_in(f,nm):
    M=f(p[:len(flat)]).reshape(5,6,2,-1)>0; him=M[:,:,1].float().mean(1); me=M[:,:,0].float().mean(1)
    with torch.no_grad(): ins=torch.cat([f(q) for q in x.split(AT_ONCE)])
    for t,a,b in (("him",him,me),("me",me,him)):
        sc=(a-b).min(0).values+(a-b).mean(0); 
        for j in sc.topk(2).indices.tolist(): print(f"WHO {nm} best box for {t}: {j}, in each row {[round(v,2) for v in a[:,j].tolist()]} against {[round(v,2) for v in b[:,j].tolist()]}",[TEXT[i] for i in ins[:,j].topk(3).indices.tolist()])
    q=f(p[-20:]).reshape(5,4,-1)>0; lost=tot=sub=0
    for i in range(5):
        for k in range(3): lost+=(q[i,k]&~q[i,k+1]).sum().item(); tot+=q[i,k].sum().item(); sub+=not (q[i,k]&~q[i,k+1]).any()
    print(f"WHO {nm}: something is added to a sentence 15 times. All old boxes still there {sub} of 15. Lost {100*lost/tot:.0f}% of the old boxes. Boxes for the 4 lengths:",[round(v,1) for v in q.sum(2).float().mean(0).tolist()])
b=Boxes(x); b.load_state_dict(kept["boxes"])
with torch.no_grad(): boxes_in(b,"always 8")
class Free(Boxes):  # 8 on average over the whole heap, and not 8 for each sentence. Afterwards: everything over one fixed height
    height=None
    def forward(self,x):
        much=torch.relu(x@self.into.T+self.bias)
        h=self.height if self.height is not None else much.flatten().topk(KEPT*len(x)).values[-1].detach()
        return much*(much>=h)
torch.manual_seed(0); fr=Free(x)
o=io.StringIO()
with contextlib.redirect_stdout(o): fr.learn(x)
print("WHO free:",o.getvalue().strip().split("\n")[-1])
with torch.no_grad():
    fr.height=torch.relu(x[:8192]@fr.into.T+fr.bias).flatten().topk(KEPT*8192).values[-1]; c=torch.cat([(fr(q)>0).sum(1) for q in x.split(AT_ONCE)]).float(); print("WHO free: boxes in a sentence: %d to %d, typical %d"%(c.min(),c.max(),c.median())); boxes_in(fr,"as many as it needs")

D=A[:,:,1]-A[:,:,0]; P_=normalize(p[:len(flat)]); at=lambda k,j,w:(k*6+j)*2+w
def nearest(v,skip): h=normalize(v)@P_.T; h[torch.arange(len(v)),torch.tensor(skip,device=CARD)]=-9; return h.argmax(1).tolist()
me=[(k,j) for k in range(5) for j in range(6)]; stay=nearest(torch.stack([A[k,j,0] for k,j in me]),[at(k,j,0) for k,j in me]); print("CTL nothing added, own twin is already the closest:",sum(n==at(k,j,1) for n,(k,j) in zip(stay,me)),"of 30")
closer=tot=0; twin=0
for k,j in me:
    d=D[[i for i in range(5) if i!=k]].mean((0,1)); v=normalize(A[k,j,0]+d,dim=0); twin+=(v@P_[at(k,j,1)]>v@P_[at(k,j,0)]).item()
    # me in one story + another story of him: does (this what) + (that who) give (this what, him)? the me sentence itself is allowed here
print("CTL direction added, closer to the him twin than to the sentence it came from:",twin,"of 30")
# who comes from a different story altogether: him(pain) - me(pain) + me(desire)
hit=n=0
import random; random.seed(0)
for _ in range(400):
    k,j=random.choice(me); k2,j2=random.choice(me)
    if k==k2: continue
    v=normalize(A[k,j,0]+D[k2,j2],dim=0); h=P_@v; n+=1; hit+=h.argmax().item()==at(k,j,1)
print("CTL one single him-me from another row, added: its own twin comes first of all 60 in %.0f%%"%(100*hit/n))
# (i+j)(o+u+...): how much of the 10 averages is who + what, and how much is only there together
c=A.mean(1); g=c.mean((0,1)); row=c.mean(1)-g; who=c.mean(0)-g; full=(c-g).square().sum(); both=(c-g-row[:,None]-who[None]).square().sum()
print("CTL of the differences between the 10 averages: what %.0f%%, who %.0f%%, only together %.0f%%"%(100*2*row.square().sum()/full,100*5*who.square().sum()/full,100*both/full))
rng=torch.Generator().manual_seed(1); z=[]
for _ in range(200):
    s_=(torch.rand(5,6,generator=rng)<.5).long().to(CARD); sw=torch.stack([torch.where(s_[...,None]==0,A[:,:,0],A[:,:,1]),torch.where(s_[...,None]==0,A[:,:,1],A[:,:,0])],2); c=sw.mean(1); g=c.mean((0,1)); w=c.mean(0)-g; r_=c.mean(1)-g; z.append(((5*w.square().sum())/((c-g-r_[:,None]).square().sum())).item())
c=A.mean(1); g=c.mean((0,1)); r_=c.mean(1)-g; w=c.mean(0)-g; print("CTL of what changes from me to him, the same in every row: %.0f%%. Swapped at random: %.0f%%"%(100*(5*w.square().sum())/((c-g-r_[:,None]).square().sum()),100*sum(z)/200))
# is it who, or is it any small word? the same with yesterday/tomorrow
W2=[("Yesterday "+a[0].lower()+a[1:] if not a.startswith("I ") else "Yesterday "+a) for r in T.values() for a,_ in r]; q=normalize(points(W2)-usual).reshape(5,6,-1); E_=normalize((q-A[:,:,0]).mean(1)); print("CTL for comparison, putting 'yesterday' in front, same direction in the rows: %.2f; against him-me: %.2f"%((E_@E_.T)[~torch.eye(5,dtype=bool,device=CARD)].mean(),(E_*normalize(D.mean(1))).sum(1).mean()))
with torch.no_grad():
    much=torch.relu(x[:4096]@fr.into.T+fr.bias).flatten().sort(descending=True).values
    for k in (8,16,32):
        fr.height=much[k*4096]; q=fr(p[-20:]).reshape(5,4,-1)>0; lost=sum((q[i,j]&~q[i,j+1]).sum().item() for i in range(5) for j in range(3)); tot=q[:,:3].sum().item(); sub=sum(not (q[i,j]&~q[i,j+1]).any() for i in range(5) for j in range(3)); print("CTL about",k,"boxes a sentence: old boxes all still there",sub,"of 15, lost %.0f%%"%(100*lost/tot))
