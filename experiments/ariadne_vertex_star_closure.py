#!/usr/bin/env python3
"""Exact vertex-star language of all finite hierarchical patches.
Complete AND partial stars retained, ensuring no boundary-star omission.
At each refinement vertex w=2v+b (b in {-1,0,1}^4), its incident fine
cells map to coarse cells incident to v. All 81 offset choices are stable
under proper signed rotations; canonicalize via every possible root frame.
This is an exact orbit closure, with complete and partial stars.
"""
import collections,itertools,json,runpy,functools,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot'
m=runpy.run_path(str(ROOT/'experiments/ariadne_relaxed_periodic_witness.py'))
I,Z,act,add,sub,cells,skin,rel=(m[k] for k in 'I Z act add sub cells skin rel'.split());comp=m['v']['comp'];B=m['v']['B'];inv=m['v']['inv']
BITS=list(itertools.product((0,1),repeat=4));OFFS=list(itertools.product((-1,0,1),repeat=4));O=frozenset(itertools.product((-1,1),repeat=4))
def tup(p):return tuple(map(tuple,p))
K=[tup(p) for p in json.loads((BASE/'relaxed-periodic-witness.json').read_text())['children']]
def incident(v):return frozenset(add(tuple(2*x for x in v),d) for d in O)
@functools.lru_cache(None)
def occ(p):return cells(p)&O
def norm(p,v):return p[0],sub(p[1],v)
def vert(p):
 return {tuple((a+b)//2 for a,b in zip(x,d)) for x in cells(p) for d in O}
@functools.lru_cache(None)
def children(p):
 k=(p[0],tuple(2*t for t in p[1]));cs=[comp(k,q) for q in K]
 data={b:set() for b in OFFS}
 for q in cs:
  for x in cells(q):
   if any(a not in (-3,-1,1,3) for a in x):continue
   for b in itertools.product(*( (-1,) if a==-3 else (-1,0) if a==-1 else (0,1) if a==1 else (1,) for a in x)):
    data[b].add(norm(q,b))
 return tuple(frozenset(data[b]) for b in OFFS)
@functools.lru_cache(maxsize=30000)
def canon(S):
 return min(tuple(sorted(comp((inv(p[0]),Z),q) for q in S)) for p in S)
def star_ok(S):
 cs=[occ(p) for p in S];assert all(cs) and sum(map(len,cs))==len(set().union(*cs));return sum(map(len,cs))==16
def main():
 start=time.monotonic();W={canon(frozenset({norm((I,Z),x)})) for x in vert((I,Z))};queue=list(W);rounds=[len(W)];i=0;cap=100000
 while i<len(queue):
  S=queue[i];i+=1
  cs=[children(p) for p in S]
  for j in range(len(OFFS)):
   Q=frozenset().union(*(a[j] for a in cs))
   if not Q:continue
   Q=canon(Q)
   if Q not in W:
    assert len(W)<cap,'bounded closure limit'
    W.add(Q);queue.append(Q)
  if i%1000==0:print('processed',i,'seen',len(W),flush=True)
 full=[S for S in W if star_ok(S)]
 # Original periodic witness: obtain every complete vertex star using the finite quotient.
 own={}
 for j,p in enumerate(K):
  for x in cells(p):own[m['residue'](x)]=(j,x)
 per=set()
 for bits,fval in itertools.product(BITS,range(15)):
  # representative v on lattice of vertices: v=bits + 2*(fval,0,0,0)
  a=add(bits,(2*fval,0,0,0))
  S=set()
  for x in incident(a):
   j,y=own[m['residue'](x)];t=tuple(z//2 for z in sub(x,y));assert m['lattice'](t)
   p=(K[j][0],add(K[j][1],t));S.add(norm(p,a))
  S=frozenset(S);assert star_ok(S);per.add(canon(S))
 outside=per-set(full)
 def ser(S):return sorted(S)
 r={'all_stars':len(W),'complete_stars':len(full),'periodic_stars':len(per),'periodic_stars_absent_from_hierarchy':len(outside),'processed':i,'seconds':round(time.monotonic()-start,3),'complete':sorted(map(ser,full)),'periodic':sorted(map(ser,per)),'scope':'Exact complete and partial vertex-star closure of repeated fixed F129 substitution up to proper rotations; periodic quotient exact. Presence/absence refers to generated hierarchy, not all marked tilings unless extra proof.'}
 (BASE/'vertex-star-closure.json').write_text(json.dumps(r,separators=(',',':'))+'\n');print({k:v for k,v in r.items() if k not in ('complete','periodic')})
if __name__=='__main__':main()
