#!/usr/bin/env python3
"""Small independent vertex-pocket occupation model: each tile assigns
one equal microbox per incident octant. Exact-cover identities over complete
hierarchical vertex stars. Test a bounded selection of novel periodic rows.
This is only a voxel feasibility diagnostic, not a finished physical tile.
"""
import collections,itertools,json,runpy,time
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import milp,Bounds,LinearConstraint
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot'
v=runpy.run_path(str(ROOT/'experiments/verify_ariadne_unmarked_parent.py'))
I,Z,act,add,sub,inv,cells=(v[k] for k in 'I Z act add sub inv cells'.split());O=list(itertools.product((-1,1),repeat=4))
def tup(p):return tuple(map(tuple,p))
def variable(p,d):
 g,t=p;gi=inv(g);return act(gi,tuple(-x for x in t)),act(gi,d)
def eq(S,d):return tuple(sorted(variable(tup(p),d) for p in S))
def main():
 start=time.monotonic();data=json.loads((BASE/'vertex-star-closure.json').read_text())
 rows={eq(S,d) for S in data['complete'] for d in O}
 per={eq(S,d) for S in data['periodic'] for d in O}
 variables=sorted({x for r in rows|per for x in r});idx={x:i for i,x in enumerate(variables)}
 rows=sorted(rows);extra=sorted(per-set(rows),key=lambda r:(len(r),r))
 # In undeformed chair, local microbox lies in original carrier iff its
 # octant's cell center (2*v+d) is in the original 15 cell support.
 B=v['B'];base=np.array([int(add(tuple(2*a for a in v),d) in B) for v,d in variables],dtype=int)
 def matrix(rows):
  rr=[];cc=[]
  for i,r in enumerate(rows):
   for x in r:rr.append(i);cc.append(idx[x])
  return csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(rows),len(variables)))
 A=matrix(rows);P=matrix(extra);assert np.all(A@base==1) and np.all(P@base==1)
 print('vars',len(variables),'hierarchy rows',len(rows),'extra periodic rows',len(extra),flush=True)
 # Fix support-interior vertices, so no internal voids; allow exchange of a
 # microbox at each boundary star. All boxes disjoint with positive margin.
 lo=np.zeros(len(variables));hi=np.ones(len(variables))
 for i,(w,d) in enumerate(variables):
  if all(add(tuple(2*a for a in w),e) in B for e in O):lo[i]=hi[i]=1
 cons=LinearConstraint(A,1,1);found=None;attempts=[]
 for i,r in enumerate(extra[:32]):
  objective=np.zeros(len(variables))
  for x in r:objective[idx[x]]=1
  for sign in [1,-1]:
   z=milp(sign*objective,integrality=np.ones(len(variables)),bounds=Bounds(lo,hi),constraints=cons,options={'time_limit':5})
   attempts.append({'row':i,'sign':sign,'status':int(z.status),'objective':None if z.fun is None else float(z.fun)})
   if z.x is None:continue
   y=np.rint(z.x).astype(int);assert np.all(A@y==1) and np.all((y>=lo)&(y<=hi))
   if int(objective@y)!=1:
    found={'row':r,'occupancy':int(objective@y),'changed_boxes':[(variables[j],int(y[j])) for j in range(len(y)) if y[j]!=base[j]],'violated_periodic_rows':int(np.count_nonzero(P@y!=1))}
    break
  if found:break
 result={'variables':len(variables),'hierarchy_equations':len(rows),'periodic_equations':len(per),'novel_periodic_equations':len(extra),'attempts':attempts,'found':found,'seconds':round(time.monotonic()-start,3),'scope':'Binary occupancy at disjoint vertex microboxes, exact hierarchy replay and periodic rejection if found. Not a proof of continuous aperiodicity or even connected solid unless geometry checked.'}
 (BASE/'vertex-occupancy-pilot.json').write_text(json.dumps(result,indent=2)+'\n');print({k:v for k,v in result.items() if k!='attempts'},flush=True)
if __name__=='__main__':main()
