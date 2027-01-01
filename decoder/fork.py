"""
THE TOKENIZER, UNPLUGGED

What:    Points are fed straight into the small Qwen, in the place of its words. This is the tool for lab.py and mad.py.
Why:     If a meaning can be put into a model without a word, there may be a way back from boxes to text.
Expect:  Its own points, fed in by hand, must give exactly the same answer.
Result:  They do.
"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0]); from paths import *
import llama_cpp as L, ctypes, os, sys, re, numpy as np, gguf
P=os.path.expanduser("~/AI/MODELS/Qwen3.5-0.8B-BF16.gguf")
_t=[t for t in gguf.GGUFReader(P).tensors if t.name=="token_embd.weight"][0]
W=(np.ascontiguousarray(_t.data).view(np.uint16).astype(np.uint32)<<16).view(np.float32).reshape(248320,1024)
M=L.Llama(model_path=P,n_ctx=2048,n_gpu_layers=-1,verbose=False,seed=1); ctx=M._ctx.ctx; NV=M.n_vocab()
PIECE=[M.detokenize([i]).decode("utf-8","ignore") for i in range(NV)]
WORD=np.array([i for i,p in enumerate(PIECE) if len(p)>=4 and p[0]==" " and p[1:].isalpha() and p.isascii() and p.islower()])
tok=lambda s:M.tokenize(s.encode(),add_bos=False,special=True)
def run(E,start=0,clear=True):
    E=np.ascontiguousarray(E,dtype=np.float32); n=len(E); b=L.llama_batch_init(n*4,E.shape[1],1); b.n_tokens=n
    ctypes.memmove(b.embd,E.ctypes.data,E.nbytes)
    for i in range(n):
        for k in range(4): b.pos[i+k*n]=start+i if k<3 else 0
        b.n_seq_id[i]=1; b.seq_id[i][0]=0; b.logits[i]=i==n-1
    if clear: L.llama_memory_clear(L.llama_get_memory(ctx),True)
    r=L.llama_decode(ctx,b); L.llama_batch_free(b)
    if r: raise RuntimeError(f"decode {r}")
    x=np.ctypeslib.as_array(L.llama_get_logits_ith(ctx,-1),shape=(NV,)).astype(np.float64); x=x-x.max(); return x-np.log(np.exp(x).sum())
def emb(parts):  # text stays text, an array is one or more points
    return np.concatenate([W[tok(p)] if isinstance(p,str) else np.atleast_2d(p) for p in parts])
def write(parts,n=28):
    E=emb(parts); z=run(E); at=len(E); out=[]
    for _ in range(n):
        t=int(z.argmax()); 
        if t==M.token_eos(): break
        out.append(t); z=run(W[[t]],at,False); at+=1
    return M.detokenize(out).decode("utf-8","ignore")
def top(z,k=8): return [PIECE[WORD[j]][1:] for j in np.argsort(-z[WORD])[:k]]
if __name__=="__main__":
    s="A fish is eaten by a"; z=run(emb([s])); M.reset(); M.eval(tok(s)); y=np.ctypeslib.as_array(L.llama_get_logits_ith(ctx,-1),shape=(NV,)).astype(float); y=y-y.max(); y-=np.log(np.exp(y).sum())
    print("SOCKET same answer through the points as through the numbers? biggest gap",abs(z-y).max(),top(z),top(y)); print(write(["The cake is burning and I have no gloves. So I"]))
    n=np.linalg.norm(W[WORD],axis=1); print("words",len(WORD),"length of a word point",n.mean(),n.std())
    import json; json.dump([PIECE[i][1:] for i in WORD],open("qwords.json","w"))
