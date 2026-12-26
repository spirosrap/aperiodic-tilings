#!/usr/bin/env python3
"""Exact rational row reduction: can arbitrary real microbox occupations
satisfying hierarchical star identities violate the periodic witness?
Differences from original occupations have homogeneous RHS zero.
"""
import itertools,json,runpy,time
from pathlib import Path
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot';v=runpy.run_path(str(ROOT/'experiments/verify_ariadne_unmarked_parent.py'))
I,Z,act,add,sub,inv,cells=(v[k] for k in 'I Z act add sub inv cells'.split());O=list(itertools.product((-1,1),repeat=4))
def variable(p,d):
 g,t=map(tuple,p);gi=inv(g);return act(gi,tuple(-x for x in t)),act(gi,d)
def eq(S,d):return tuple(sorted(variable(p,d) for p in S))
def main():
 start=time.monotonic();data=json.loads((BASE/'vertex-star-closure.json').read_text());rows={eq(S,d) for S in data['complete'] for d in O};per={eq(S,d) for S in data['periodic'] for d in O}
 V=sorted({x for r in rows|per for x in r});idx={x:i for i,x in enumerate(V)}
 basis={}
 def reduce(r):
  q={idx[x]:F(1) for x in r}
  while q:
   k=min(q)
   if k not in basis:break
   c=q[k]
   for j,v in basis[k].items():
    x=q.get(j,F(0))-c*v
    if x:q[j]=x
    elif j in q:del q[j]
  return q
 for r in sorted(rows,key=lambda r:(len(r),r)):
  q=reduce(r)
  if q:
   k=min(q);c=q[k];basis[k]={j:v/c for j,v in q.items()}
 remaining=[r for r in sorted(per) if reduce(r)]
 r={'variables':len(V),'hierarchy_rows':len(rows),'rank':len(basis),'free_dimensions':len(V)-len(basis),'periodic_rows':len(per),'not_forced_by_hierarchy_rows':len(remaining),'first_unforced_rows':remaining[:8],'seconds':round(time.monotonic()-start,3),'scope':'Exact rational span only. If no unforced rows, any octant-box occupation preserving every hierarchical star necessarily also preserves every periodic witness star, irrespective of binary feasibility.'}
 (BASE/'vertex-row-span.json').write_text(json.dumps(r,indent=2)+'\n');print(r)
if __name__=='__main__':main()
