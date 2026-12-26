#!/usr/bin/env python3
"""Exact symmetry and hierarchy-occurrence audit for the panel-height relaxation.
Conjugating an entire registered tiling preserves legal occupancy and contacts
when the contact language is invariant and the coordinate permutation preserves C.
"""
import argparse,collections,itertools,json,pathlib,runpy
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];m=runpy.run_path(str(ROOT/'lean/F129/u_pr_cnf.py'));kids=m['kids'];compose=m['compose'];inverse=m['inverse'];relative=m['relative'];cells=m['cells'];boundary=m['boundary'];I=m['root'][0];Z=(0,0,0,0);root=(I,Z)
def poses(xs):return {(tuple(g),tuple(t)) for g,t in xs}
def lift(p):return p[0],tuple(2*t for t in p[1])
def conjugate(g,p):q=(g,Z);return compose(compose(q,p),inverse(q))
def actual(addr):
 p=root
 for i in addr:p=compose(lift(p),kids[i])
 return p
def history():
 # Store concrete occurrence witnesses at each expansion level, not merely language membership.
 W={relative(a,b):((i,),(j,)) for i,a in enumerate(kids) for j,b in enumerate(kids) if a!=b and boundary(a)&cells(b)};hist=[len(W)]
 for _ in range(5):
  nxt=dict(W)
  for p,(x,y) in W.items():
   a,b=actual(x),actual(y);assert relative(a,b)==p and len(x)==len(y)
   left=[compose(lift(a),c) for c in kids];right=[compose(lift(b),c) for c in kids]
   for i,a1 in enumerate(left):
    for j,b1 in enumerate(right):
     assert not cells(a1)&cells(b1)
     if boundary(a1)&cells(b1):nxt.setdefault(relative(a1,b1),(x+(i,),y+(j,)))
  hist.append(len(nxt))
  if len(nxt)==len(W):break
  W=nxt
 assert hist==[52,74,80,80]
 # Every witness lies within a sufficiently deep double inflation of root:
 # zero-anchor identity child 1 can prefix an odd-length address without changing the pose.
 for p,(x,y) in W.items():
  if len(x)%2:x=(1,)+x;y=(1,)+y
  a,b=actual(x),actual(y);assert relative(a,b)==p and not cells(a)&cells(b) and boundary(a)&cells(b)
  W[p]=(x,y)
 return hist,W
def main(out):
 atlas=json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/atlas-output.json').read_text());A=poses(atlas['closure'][-1]['poses']);B=poses(atlas['closure'][0]['poses']);L=poses(json.loads((ROOT/'evidence/ariadne-panel-key-pilot/panel-profiles.json').read_text())['accepted_poses']);assert len(L)==1896 and len(A)==129 and len(B)==80
 hist,W=history();assert set(W)==B
 S=[g for g in itertools.permutations(I) if {conjugate(g,p) for p in L}==L];assert len(S)==24 and all(cells((g,Z))==cells(root) for g in S)
 SA=[g for g in S if {conjugate(g,p) for p in A}==A];assert len(SA)==1
 actual_union={}
 for g in S:
  for p,w in W.items():actual_union.setdefault(conjugate(g,p),{'conjugator':g,'source':p,'addresses':w})
 assert len(actual_union)==470 and len(set(actual_union)-A)==354
 remaining=set(L);orbits=[]
 while remaining:
  rep=min(remaining);orbit={conjugate(g,q) for g in S for q in [rep,inverse(rep)]};assert orbit<=L
  entry={'id':len(orbits),'representative':rep,'members':sorted(orbit),'size':len(orbit),'original_count':len(orbit&A),'hierarchy_count':len(orbit&B),'known_occurring':len(orbit&actual_union.keys()),'extra_count':len(orbit-A)}
  assert entry['known_occurring'] in (0,len(orbit));orbits.append(entry);remaining-=orbit
 out.write_text(json.dumps({'hierarchy_sizes':hist,'relaxed_symmetry_count':len(S),'original_symmetry_count':len(SA),'orbits':orbits,'known_occurring_contacts':len(actual_union),'known_occurring_extras':len(set(actual_union)-A),'occurrence_witnesses':[{'pose':p,**v} for p,v in sorted(actual_union.items())]},indent=2)+'\n');print('Relaxed contact orbits:',len(orbits),'known occurring orbits:',sum(bool(x['known_occurring']) for x in orbits),'unclassified orbits:',sum(not x['known_occurring'] for x in orbits),'known contacts:',len(actual_union),'extras:',len(set(actual_union)-A))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=P);a=ap.parse_args();main(a.out)
