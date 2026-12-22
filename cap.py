import sys,time,random,json,threading
from pysat.solvers import Cadical195,Glucose4
from pysat.card import CardEnc,EncType
def load(name):
    L=[list(map(int,l.split())) for l in open(f'planes/{name}.pl') if l.strip()]
    t=list(map(int,open(f'planes/{name}.gen').read().split()));v=273
    G=[[x-v for x in t[i+v:i+2*v]] for i in range(0,len(t),2*v)];idx={tuple(sorted(l)):i for i,l in enumerate(L)}
    for g in G: assert sorted(g)==list(range(v)) and all(tuple(sorted(g[p] for p in l)) in idx for l in L)
    return L,G,idx
def dual(L,G,idx):
    D=[[] for _ in range(273)]
    for i,l in enumerate(L):
        for p in l:D[p].append(i)
    return D,[[idx[tuple(sorted(g[p] for p in l))] for l in L] for g in G]
def mul(a,b): return [b[x] for x in a]
def order(g):
    from math import gcd
    o=1;seen=set()
    for s in range(273):
        if s in seen: continue
        c=0;x=s
        while x not in seen: seen.add(x);x=g[x];c+=1
        o=o*c//gcd(o,c)
    return o
def power(g,k):
    r=list(range(273))
    while k:
        if k&1:r=mul(r,g)
        g=mul(g,g);k>>=1
    return r
def orbits(gs):
    P=list(range(273))
    def f(x):
        while P[x]!=x:P[x]=P[P[x]];x=P[x]
        return x
    for g in gs:
        for i in range(273):P[f(i)]=f(g[i])
    return [f(i) for i in range(273)]
def solve(L,gs,C,tl): return solve_orb(L,orbits(gs),C,tl)
def solve_orb(L,o,C,tl):
    r=sorted(set(o));ix={x:i+1 for i,x in enumerate(r)};top=len(r);cl=[];rows=set()
    for l in L: rows.add(tuple(sorted(ix[o[p]] for p in l)))
    for w in rows:
        cl.append(sorted(set(w)))
        c=CardEnc.atmost(list(w),C,top_id=top,encoding=EncType.seqcounter) if len(set(w))==len(w) else None
        if c is None:   # weighted at most: DP on multiplicities
            from collections import Counter
            m=sorted(Counter(w).items(),key=lambda t:-t[1]);free=[]
            for v,k in m:
                if k>C: cl.append([-v])
                else: free.append((v,k))
            # sequential weighted counter
            prev=None
            for v,k in free:
                cur=list(range(top+1,top+C+1));top+=C   # cur[j]: sum>=j+1
                for j in range(k): cl.append([-v,cur[j]])
                if prev:
                    for j in range(C):
                        cl.append([-prev[j],cur[j]])
                        if j+k<C: cl.append([-prev[j],-v,cur[j+k]])
                        else: cl.append([-prev[j],-v])
                prev=cur
        else: top=max(top,c.nv);cl+=c.clauses
    S=Glucose4(bootstrap_with=cl,use_timer=True);t=threading.Timer(tl,lambda:S.interrupt());t.start()
    s=S.solve_limited(expect_interrupt=True);t.cancel();M=S.get_model() if s else None;S.delete()
    if s: return len(r),[p for p in range(273) if M[ix[o[p]]-1]>0]
    return len(r),s
def check(L,s): s=set(s);h=[len(s&set(l)) for l in L];return min(h),max(h)
if __name__=='__main__':
    names=sys.argv[1].split(',');C=int(sys.argv[2]);T=float(sys.argv[3]);tl=float(sys.argv[4]);rng=random.Random(int(sys.argv[5]))
    for nm in names:
        L,G,idx=load(nm)
        for d in (0,1):
            LL,GG=(L,G) if not d else dual(L,G,idx)
            t0=time.time();st={};got=None
            while time.time()-t0<T and not got:
                g=list(range(273))
                for _ in range(rng.randrange(5,25)): g=mul(g,rng.choice(GG))
                o=order(g);ds=[k for k in range(2,o+1) if o%k==0]
                if not ds: continue
                k=rng.choice(ds);h=power(g,o//k);k0,s=solve(LL,[h],C,tl)
                if isinstance(s,list): got=(k,k0,s)
                else: st.setdefault((k,k0),[0,0])[0 if s is False else 1]+=1
            if got:
                print(('d' if d else '')+nm,'FOUND order',got[0],'orbits',got[1],'size',len(got[2]),check(LL,got[2]),round(time.time()-t0,1),flush=True)
                open(f'found{C}.txt','a').write(json.dumps([('d' if d else '')+nm,got[0],got[2]])+'\n')
            else: print(('d' if d else '')+nm,'none',{str(k):v for k,v in sorted(st.items())},flush=True)
