"""Bounded face-obstruction counting certificate, 25 Dec 2026.

Run after reproduce.sh:
  PYTHONPATH=.work/upstream python3 experiments/face_obstruction.py

Proves a specific family fails C1 via a finite witness scheme, not global
impossibility. See notes/face-obstruction.md for the free-frame argument.
Uses only standard library and the pinned upstream chair geometry.
"""
from chairN import *
from cert6 import canonical_frames,perm_sign
from itertools import product, permutations
from collections import Counter
import random
N=4; ident=tuple(range(N)); zero=(0,)*N; I=identity(N); neg=(ident,(-1,)*N); t=(0,1,1,1)
base=Chair(N,canonical_frames(N))
U=base.U
assert U[:8]==list(product((0,),(0,1),(0,1),(0,1)))
assert len(U)==15
keys={i+1:v for i,v in enumerate(U)}
pairs=[(1,8),(2,7),(3,6),(4,5)]
ps=list(permutations(range(N)))
def choices(i):return [p for p in ps if perm_sign(p)==(-1)**sum(keys[i])]
def frame(i,p):return (p,tuple((-1)**b for b in keys[i]))
def rel(a,b):return compose(inverse(a),compose(neg,b))
def contacts(ch,A,B):
 X=set(ch.cubes(A)); Y=set(ch.cubes(B))
 return X.isdisjoint(Y) and any(vadd(c,d) in Y for c in X for d in ch.dirs)
def pose_at(ch, path):
 G,T=ch.id,zero
 for k,i in zip(range(len(path),0,-1),path):
  G,T=ch.sub_children(G,T,k)[i]
 return (G,T)
def limited_seed(p1,p5,p8,R):
 fr={keys[1]:p1,keys[5]:p5,keys[8]:p8}
 ch=Chair(N,fr)
 A=pose_at(ch,(0,1,5));B=pose_at(ch,(1,8,8))
 return contacts(ch,A,B) and ch.rel(A,B) in R
def pair_options(i,j,R):
 return [(pa,pb) for pa in choices(i) for pb in choices(j) if (rel(frame(i,pa),frame(j,pb)),zero) in R]
results=[]
count=0
for p1 in choices(1):
 if p1[0]!=0:continue
 for p8 in choices(8):
  r=rel(frame(1,p1),frame(8,p8))
  R=frozenset(((r,zero),(inverse(r),zero)))
  opts=[pair_options(i,j,R) for i,j in pairs[1:]]
  seed=[(p4,p5) for p4,p5 in opts[2] if limited_seed(p1,p5,p8,R)]
  n=len(opts[0])*len(opts[1])*len(seed)
  if n:
   count+=n;results.append((p1,p8,R,opts[0],opts[1],seed,n))
print('qualifying first pairs:',len(results),'face assignments:',count,'full assignments:',count*12**7,flush=True)
print('subtotal counts:',Counter(x[-1] for x in results))
assert count==108 and len(results)==3
assert any((p1,p8)==(ident,(1,0,2,3)) for p1,p8,*_ in results)
print('canonical included: True')
# Random positive family witness check: exact all-child geometry and relative contacts, no scan needed.
def demands(ch,g,T):
 A=ch.children;B=[(compose(g,h),vadd(T,apply(g,tau))) for h,tau in A]
 ac=[set(ch.cubes(p)) for p in A];bc=[set(ch.cubes(p)) for p in B]
 assert sum(map(len,ac))==len(set.union(*ac))==240
 assert sum(map(len,bc))==len(set.union(*bc))==240
 assert set.union(*ac).isdisjoint(set.union(*bc))
 out=[]
 for i,X in enumerate(ac):
  halo={vadd(c,d) for c in X for d in ch.dirs}-X
  for j,Y in enumerate(bc):
   if not halo.isdisjoint(Y):out.append((i,j,ch.rel(A[i],B[j])))
 return out
# Exhaust every counted eight-frame skeleton. The seven free frames do not
# influence the geometry of any child nor the labels of the touching pairs.
checked=0
for p1,p8,R,o27,o36,o45,_ in results:
 for opt27,opt36,opt45 in product(o27,o36,o45):
  fr=canonical_frames(N)
  fr[keys[1]],fr[keys[8]]=p1,p8
  for (i,j),(pa,pb) in zip(pairs[1:],(opt27,opt36,opt45)):
   fr[keys[i]],fr[keys[j]]=pa,pb
  ch=Chair(N,fr)
  A=pose_at(ch,(0,1,5));B=pose_at(ch,(1,8,8))
  assert contacts(ch,A,B) and ch.rel(A,B) in R
  d4=demands(ch,neg,vscale(4,t))
  assert {(i,j) for i,j,x in d4}=={(i,j) for i,j in pairs}|{(j,i) for i,j in pairs}
  assert {x for i,j,x in d4}<=R
  assert demands(ch,neg,vscale(2,t))==[(1,1,(neg,vscale(2,t)))]
  assert demands(ch,neg,t)==[(1,1,(neg,t))]
  checked+=1
assert checked==count
print('all',checked,'face skeletons checked, including the seed and 3-step witness',flush=True)
rng=random.Random(2)
for n in range(30):
 p1,p8,R,o27,o36,o45,_=rng.choice(results)
 fr={keys[1]:p1,keys[8]:p8}
 for (i,j),opts in zip(pairs[1:],[o27,o36,o45]):
  fr[keys[i]],fr[keys[j]]=rng.choice(opts)
 for i in range(9,16): fr[keys[i]]=rng.choice(choices(i))
 ch=Chair(N,fr)
 P0,k=__import__('cert3').language(ch,verbose=False)
 assert R<=P0
 d4=demands(ch,neg,vscale(4,t));assert len(d4)==8 and {x for i,j,x in d4}<=R
 d2=demands(ch,neg,vscale(2,t));assert d2==[(1,1,(neg,vscale(2,t)))]
 d1=demands(ch,neg,t);assert d1==[(1,1,(neg,t))]
print('30 randomized completions verified with exact cells and language',flush=True)
