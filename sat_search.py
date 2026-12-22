import sys,time,random,json
from collections import Counter
from cap import *
def sig(L,o):
    c=Counter(o);sz=sorted(c.values());r=Counter(tuple(sorted(Counter(c[o[p]] for p in l).items())) for l in L)
    return hash((tuple(sz),tuple(sorted(r.items()))))
TL=tuple(map(float,sys.argv[7].split(","))) if len(sys.argv)>7 else (1,6,20)
names=sys.argv[1].split(',');C=int(sys.argv[2]);T=float(sys.argv[3]);lo,hi=int(sys.argv[4]),int(sys.argv[5]);rng=random.Random(int(sys.argv[6]))
for nm in names:
    dl=nm.startswith('d') and nm not in('desarg','demp','dsfp');L,G,idx=load(nm[1:] if dl else nm)
    if dl:L,G=dual(L,G,idx)
    t0=time.time();seen={};q=[];got=None;st=Counter()
    def rnd():
        g=list(range(273))
        for _ in range(rng.randrange(5,30)): g=mul(g,rng.choice(G))
        o=order(g);d=rng.choice([k for k in range(1,o+1) if o%k==0]);return power(g,d)
    while time.time()-t0<T*.25:
        gs=[rnd() for _ in range(rng.choice((1,1,2,2,3)))];o=orbits(gs);k=len(set(o))
        if lo<=k<=hi:
            s=sig(L,o)
            if s not in seen: seen[s]=1;q.append((k,o))
    q.sort(key=lambda t:t[0]);n0=len(q)
    for tl in TL:
        rest=[]
        for k,o in q:
            if time.time()-t0>T or got: break
            _,s=solve_orb(L,o,C,tl)
            if isinstance(s,list): got=(k,s)
            elif s is False: st['no']+=1
            else: rest.append((k,o))
        q=rest
    if got:
        print(nm,'FOUND orbits',got[0],'size',len(got[1]),check(L,got[1]),round(time.time()-t0,1),flush=True)
        open(f'found{C}.txt','a').write(json.dumps([nm,got[0],got[1]])+'\n')
    else: print(nm,'none; grupos',n0,'imposibles',st['no'],flush=True)
