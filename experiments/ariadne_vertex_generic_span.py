#!/usr/bin/env python3
"""Exact fraction-free row-span test for arbitrary pointwise occupation
inside disjoint vertex neighborhoods. One orbit of a generic point under
the 192 proper signed permutations is free, hence captures all formal
pointwise identities. A zero residual forces the periodic coverage sum.
"""
import itertools,json,runpy,time,math,functools
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot';v=runpy.run_path(str(ROOT/'experiments/verify_ariadne_unmarked_parent.py'))
I,Z,act,inv=(v[k] for k in 'I Z act inv'.split())
G=[tuple(s[i]*p[i] for i in range(4)) for p in itertools.permutations(I) for s in itertools.product((-1,1),repeat=4) if (sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))+s.count(-1))%2==0];assert len(G)==192
gids={g:i for i,g in enumerate(G)}
@functools.lru_cache(None)
def mode(g):return tuple(gids[act(inv(g),h)] for h in G)
def rows(S):
 p=[tuple(map(tuple,p)) for p in S]
 return [(act(inv(g),tuple(-x for x in t)),mode(g)) for g,t in p]
def main():
 start=time.monotonic();data=json.loads((BASE/'vertex-star-closure.json').read_text());hier=[rows(S) for S in data['complete']];per=[rows(S) for S in data['periodic']]
 V=sorted({w for r in hier+per for w,_ in r});idx={w:i*192 for i,w in enumerate(V)}
 def row(r,h):return tuple(sorted(idx[w]+m[h] for w,m in r))
 R={row(r,h) for r in hier for h in range(192)};P={row(r,h) for r in per for h in range(192)}
 print('variables',len(V)*192,'hierarchy rows',len(R),'periodic rows',len(P),flush=True)
 basis={};max_coeff=0;max_width=0
 def reduce(r):
  q={j:1 for j in r}
  while q:
   k=min(q)
   if k not in basis:return q
   c=q[k];b=basis[k];a=b[k]
   if a!=1:q={j:x*a for j,x in q.items()}
   for j,x in b.items():
    z=q.get(j,0)-c*x
    if z:q[j]=z
    elif j in q:del q[j]
   if a!=1 and q:
    d=math.gcd(*q.values())
    if d>1:q={j:x//d for j,x in q.items()}
  return q
 for count,r in enumerate(sorted(R,key=lambda r:(len(r),r)),1):
  q=reduce(r)
  if q:
   k=min(q)
   if q[k]<0:q={j:-x for j,x in q.items()}
   d=math.gcd(*q.values())
   if d>1:q={j:x//d for j,x in q.items()}
   basis[k]=q;max_coeff=max(max_coeff,max(map(abs,q.values())));max_width=max(max_width,len(q))
  if count%50000==0:print('processed',count,'rank',len(basis),'seconds',round(time.monotonic()-start,1),flush=True)
 remaining=[]
 for r in sorted(P):
  if reduce(r):remaining.append(r)
 r={'variables':len(V)*192,'hierarchy_rows':len(R),'rank':len(basis),'free_dimensions':len(V)*192-len(basis),'max_basis_coeff':max_coeff,'max_basis_width':max_width,'periodic_rows':len(P),'not_forced_by_hierarchy_rows':len(remaining),'first_unforced_rows':remaining[:8],'seconds':round(time.monotonic()-start,3),'scope':'Exact integer fraction-free row-span. A free generic proper-frame point orbit covers any point in a vertex pocket by specialization (stabilizers identify variables). Zero unforced periodic rows excludes arbitrary independently confined vertex-pocket occupancy redesigns preserving the hierarchy and incident tile neighborhoods, but not features extending outside those neighborhoods or nonlocal deformation.'}
 (BASE/'vertex-generic-span.json').write_text(json.dumps(r,indent=2)+'\n');print(r,flush=True)
if __name__=='__main__':main()
