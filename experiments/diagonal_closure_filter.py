from pathlib import Path
import os
WORK=Path(os.environ.get("CHAIR_DIAGONAL_WORK",".work/diagonal-study"))
WORK.mkdir(parents=True,exist_ok=True)
from central_inversion_filter import *
from chairN import vsub
from functools import reduce
import json,sys
from itertools import product
from operator import or_
from time import perf_counter
def deep(x):return tuple(deep(y) for y in x) if isinstance(x,list) else x
base=Chair(4,canonical_frames(4))
stride=(1,16,256,4096)
def bits(cubes):
 return reduce(or_,(1<<sum((x+8)*s for x,s in zip(c,stride)) for c in cubes),0)
def cell(c):return tuple((x-1)//2 for x in c)
def shift(mask,t):
 d=sum(a*s for a,s in zip(t,stride));return mask<<d if d>=0 else mask>>(-d)
cells=[set(cell(c) for c in base.cubes(p)) for p in base.children]
A=set.union(*cells);a_mask=bits(A)
def halo(C):
 return {tuple(x+(s if i==j else 0) for i,x in enumerate(c)) for c in C for j in range(4) for s in (-1,1)}-C
ah=bits(halo(A)); ahs=[bits(halo(C)) for C in cells]
def gen(G):
 # G is diagonal; transform actual cells via doubled centres.
 B=[{cell(apply(G,tuple(2*x+1 for x in c))) for c in C} for C in cells]
 bm=[bits(C) for C in B];bm_all=reduce(or_,bm,0)
 rs=[range(-4,5) if s==1 else range(0,9) for s in G[1]]
 out=[]
 for t in product(*rs):
  Bt=shift(bm_all,t)
  if Bt&a_mask or not (Bt&ah):continue
  cross=[]
  for j,b in enumerate(bm):
   b=shift(b,t)
   if not ah&b:continue
   cross.extend((i,j) for i,h in enumerate(ahs) if h&b)
  assert cross
  out.append((G,t,tuple(cross)))
 return out
def deps(ch,G,t,pairs):
 A=ch.children
 return frozenset(ch.rel(A[i],(compose(G,A[j][0]),vadd(t,apply(G,A[j][1])))) for i,j in pairs)
def direct(ch,G,t):
 A=ch.children;B=[(compose(G,h),vadd(t,apply(G,tau))) for h,tau in A]
 X=[set(ch.cubes(p)) for p in A];Y=[set(ch.cubes(p)) for p in B]
 if not set.union(*X).isdisjoint(set.union(*Y)):return None
 out=[]
 for i,x in enumerate(X):
  H={vadd(c,d) for c in x for d in ch.dirs}-x
  for j,y in enumerate(Y):
   if not H.isdisjoint(y):out.append((i,j))
 return tuple(sorted(out))
def test(ch,P0,templates,verbose=False):
 # Monotone forward chaining restricted to diagonal parent frames. Each
 # required contact absent from the language delays its rule. Stop if known offset.
 P=set(P0); rules=[]
 missing=defaultdict(list);todo=[]
 for r,(G,t,pairs) in enumerate(templates):
  need=deps(ch,G,t,pairs)-P
  target=None if any(x%2 for x in t) else (G,tuple(x//2 for x in t))
  if target is not None and target in P:continue
  idx=len(rules)
  rules.append([G,t,pairs,target,len(need)])
  if not need:todo.append(idx)
  for d in need:missing[d].append(idx)
 added=[]
 for idx in todo:
  G,t,pairs,target,n=rules[idx]
  assert n==0
  if target is None:
   assert tuple(sorted(pairs))==direct(ch,G,t)
   return {'G':G,'t':t,'pairs':pairs,'added':len(added),'seed':len(P0),'total':len(P),'proof':added}
  if target in P:continue
  P.add(target);added.append((G,t,pairs))
  for j in missing.get(target,()):
   rules[j][4]-=1
   if rules[j][4]==0:todo.append(j)
 return None
if __name__=='__main__':
 t0=perf_counter()
 Gs=[J] if len(sys.argv)<2 or sys.argv[1]=='J' else [(tuple(range(4)),s) for s in product((1,-1),repeat=4) if s.count(-1)%2==0]
 templates=[]
 for G in Gs:
  R=gen(G);print('geometry',G,len(R),flush=True);templates+=R
 print('generation seconds',perf_counter()-t0,flush=True)
 rows=[json.loads(x) for x in open(str(WORK/'z4-survivors.jsonl'))]
 c=Counter()
 for row in rows:
  ch=Chair(4,{deep(k):deep(v) for k,v in row['frames']});P=deep(row['P0']);res=test(ch,P,templates)
  c['tested']+=1
  if res:
   c['rejected']+=1
   if c['rejected']==1:print('first rejection',row['index'],res,flush=True)
  if c['tested']%10==0:print(dict(c),round(perf_counter()-t0,2),flush=True)
 print('FINAL',dict(c),round(perf_counter()-t0,2),flush=True)
