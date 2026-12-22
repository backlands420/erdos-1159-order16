# many small subgroups (cyclic or 2-generated) with 55..150 orbits, no signature dedupe
import sys,random,json,time
from cap import *
nm=sys.argv[1];T=float(sys.argv[2]);rng=random.Random(int(sys.argv[3]))
dl=nm.startswith('d') and nm not in('desarg','demp','dsfp');L,G,idx=load(nm[1:] if dl else nm)
if dl:L,G=dual(L,G,idx)
def rnd():
    g=list(range(273))
    for _ in range(rng.randrange(8,40)): g=mul(g,rng.choice(G))
    return g
seen={};t0=time.time()
while time.time()-t0<T:
    H=[]
    for _ in range(rng.choice([1,1,2])):
        g=rnd();o=order(g);D=[d for d in range(2,o+1) if o%d==0]
        if D:H.append(power(g,o//rng.choice(D)))
    if not H:continue
    ob=orbits(H);k=len(set(ob))
    if 58<=k<=125:seen[tuple(ob)]=k
L2=[[len(H),k,list(o)] for o,k in seen.items()];rng.shuffle(L2)
json.dump({'L':L,'orb':L2},open(f'orb_{nm}.json','w'));print(nm,len(L2),flush=True)
