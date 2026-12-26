#!/usr/bin/env python3
"""Exact support-only coarsening test in L1.  Independent cell-center arithmetic.
All proper marks of a support are allowed; enumerate complete neighboring
parent supports by a touching child pair, then check every cross contact.
"""
import collections,itertools,json,runpy,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
m=runpy.run_path(str(ROOT/'experiments/ariadne_geometric_presence.py'));v=m['v']
I,Z,B,act,add,sub,comp,inv,cells,skin,sha=(v[k] for k in 'I Z B act add sub comp inv cells skin sha'.split())
transform=m['transform']; BASE=m['BASE']; dirs=v['dirs']
def main():
 start=time.monotonic();fn=BASE/'round-0/language.json';L={tuple(map(tuple,p)) for p in json.loads(fn.read_text())['accepted_poses']}
 P=collections.defaultdict(list)
 for p in sorted(L):P[cells(p)].append(p)
 E=[s for s in itertools.permutations(I) if sum(s[i]>s[j] for i in range(4) for j in range(i+1,4))%2==0]
 assert len(P)==102 and all(len(a)==12 and set(a)=={comp(a[0],(s,Z)) for s in E} for a in P.values())
 assert all(transform((s,Z),c) in P for s in E for c in P)
 G=m['families']()
 table=json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/frame-table.json').read_text())
 K=[(I,(1,)*4)]+[(tuple((1-2*b)*(int(j)+1) for b,j in zip(u,table[''.join(map(str,u))])),tuple(4*b for b in u)) for u in itertools.product((0,1),repeat=4) if not all(u)]
 A=frozenset(cells(a) for a in K);u=frozenset().union(*A);assert len(u)==240
 owners={x:a for a in A for x in a};outer=skin(u)
 allowed={a:{transform(k,c) for c in P} for k in K for a in [cells(k)]}
 # Every possible neighboring parent is an actual relative child contact of a root
 # child, followed by one of the 16 possible geometric role families at that child.
 cand={}; attempts=0
 for k in K:
  for c,ps in P.items():
   q=comp(k,ps[0])
   if not transform(k,c)&outer:continue  # child touching parent exterior
   for F in G:
    H=frozenset(transform(q,b) for b in F);attempts+=1
    # All parent geometries are genuine dyadic chairs; overlap with A forbidden.
    if any(b&u for b in H):continue
    if H not in cand:cand[H]=(k,ps[0])
 print('candidates',len(cand),'raw attempts',attempts,flush=True)
 good=[];odd=[];bad=[]
 for H,w in cand.items():
  # test each contact with every child of A by exact neighbor coordinates
  assert len(H)==16 and len(frozenset().union(*H))==240
  ok=True
  for b in H:
   bs=skin(b);adj={owners[x] for x in bs if x in owners}
   if any(b not in allowed[a] for a in adj):ok=False;break
  if not ok:continue
  h=frozenset().union(*H)
  lo=tuple(min(x[i] for x in h) for i in range(4));hi=tuple(max(x[i] for x in h) for i in range(4))
  assert all(y-x==6 for x,y in zip(lo,hi))
  missing=[]
  for s in itertools.product((-1,1),repeat=4):
   corner=tuple(hi[i] if s[i]>0 else lo[i] for i in range(4))
   if corner not in h:missing.append(s)
  assert len(missing)==1
  s=missing[0];t=tuple((lo[i]-1)//2 if s[i]>0 else (hi[i]+1)//2 for i in range(4))
  # The root carrier's missing corner is high in every coordinate. A sign
  # vector determines the unlabeled orientation, so choose any proper frame.
  # For an odd number of signs, swap two axis permutation entries for properness.
  g=tuple(s[i]*(i+1) for i in range(4))
  if s.count(-1)%2:g=(s[0]*2,s[1]*1,*g[2:])
  # Direct verify entire dyadic carrier reconstructed from g and t.
  predicted=frozenset(add(act(g,x),tuple(2*z for z in t)) for x in itertools.product((1,3,5,7),repeat=4) if not all(z>=5 for z in x))
  assert h==predicted
  rec={'frame':g,'translation':t,'child_contact_witness':w}
  good.append(rec)
  if any(z%2 for z in t):odd.append(rec)
  elif cells((g,tuple(z//2 for z in t))) not in P:bad.append(rec)
 r={'input_sha256':sha(fn),'registered_poses':len(L),'geometric_poses':len(P),'raw_attempts':attempts,'disjoint_touching_parent_families':len(cand),'all_cross_contacts_legal':len(good),'odd_parent_offsets':len(odd),'non_L1_even_parent_contacts':len(bad),'odd_examples':odd[:10],'bad_examples':bad[:10],'seconds':round(time.monotonic()-start,3),'scope':'All complete geometric parent pair interfaces, using necessary and sufficient L1 geometric child contacts. Independent of frame marks. A surviving interface is finite only, not global.'}
 (BASE/'geometric-coarsening-check.json').write_text(json.dumps(r,indent=2)+'\n');print(r,flush=True)
if __name__=='__main__':main()
