const fs=require('fs');const [,,nm,Cs,T,seed]=process.argv;const C=+Cs;const J=JSON.parse(fs.readFileSync('orb_'+nm+'.json'));
let s0=+seed||1;const rnd=()=>{s0^=s0<<13;s0^=s0>>>17;s0^=s0<<5;return (s0>>>0)/4294967296};const v=k=>k==0?1:(k>C?k-C:0);
for(const [d,k,orb] of J.orb){
 const id=new Map();orb.forEach(o=>{if(!id.has(o))id.set(o,id.size)});const n=id.size;const rows=new Map();
 for(const l of J.L){const m=new Map();for(const p of l){const i=id.get(orb[p]);m.set(i,(m.get(i)||0)+1)}const key=[...m].sort((a,b)=>a[0]-b[0]).join(';');rows.set(key,[...m])}
 const R=[...rows.values()],nr=R.length;const D=Array.from({length:n},()=>[]);R.forEach((r,i)=>r.forEach(([o,c])=>D[o].push([i,c])));
 const size=new Int32Array(n);orb.forEach(o=>size[id.get(o)]++);
 let found=null,it=0,best=1e9,rs=0;const t0=Date.now();
 while(Date.now()-t0<T*1000&&!found){rs++;
  const w=new Float64Array(nr).fill(1),x=new Uint8Array(n),c=new Int32Array(nr),tb=new Int32Array(n);const base=it;
  for(let p=0;p<n;p++)if(rnd()<0.12){x[p]=1;for(const [r,q] of D[p])c[r]+=q}
  for(let j=0;j<60000&&!found;j++){it++;let E=0;const bad=[];for(let l=0;l<nr;l++){const q=v(c[l]);if(q){E+=q;bad.push(l)}}
   if(E<best)best=E;if(!E){found=[...orb.keys()].filter(p=>x[id.get(orb[p])]);break}
   const l=bad[(rnd()*bad.length)|0];let bp=-1,bd=1e18;
   for(const [p] of R[l]){if(c[l]>C?!x[p]:x[p])continue;const s=x[p]?-1:1;let dl=0;for(const [m,q] of D[p])dl+=w[m]*(v(c[m]+s*q)-v(c[m]));if(tb[p]>it)dl+=1e6;dl+=rnd()*1e-3;if(dl<bd){bd=dl;bp=p}}
   if(bp<0)continue;if(bd>=0)for(const m of bad)w[m]+=1;
   const s=x[bp]?-1:1;x[bp]^=1;for(const [m,q] of D[bp])c[m]+=s*q;tb[bp]=it+2+((rnd()*5)|0)}
 }
 if(found){fs.appendFileSync('found4ls.txt',JSON.stringify([nm,d,found])+'\n');console.log(nm,'ord',d,'k',k,'FOUND size',found.length,((Date.now()-t0)/1000).toFixed(1));}
 else console.log(nm,'ord',d,'k',k,'no; best',best,'its',it);
}
