#!/usr/bin/env python3
"""Direct cell-owner replay, independent of the recursive vertex-star closure generator."""
import runpy,json,itertools,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot';v=runpy.run_path(str(ROOT/'experiments/verify_ariadne_unmarked_parent.py'))
I,Z,act,add,sub,comp,inv,cells=(v[k] for k in 'I Z act add sub comp inv cells'.split());O=list(itertools.product((-1,1),repeat=4))
def tup(p):return tuple(map(tuple,p))
def main():
 x=json.loads((BASE/'vertex-star-closure.json').read_text());full={tuple(map(tup,S)) for S in x['complete']}
 K=list(map(tup,json.loads((BASE/'relaxed-periodic-witness.json').read_text())['children']))
 P=[(I,Z)]
 for step in range(3): P=[comp((g,tuple(2*a for a in t)),q) for g,t in P for q in K]
 owner={};assert len(P)==4096
 for p in P:
  for c in cells(p):assert c not in owner;owner[c]=p
 counts=collections.Counter(tuple((a+e)//2 for a,e in zip(x,d)) for x in owner for d in O)
 seen=set();n=0
 for w,k in counts.items():
  if k!=16:continue
  S={owner[add(tuple(2*a for a in w),d)] for d in O};S={(g,sub(t,w)) for g,t in S}
  canonical=min(tuple(sorted(comp((inv(g),Z),q) for q in S)) for g,t in S)
  assert canonical in full
  seen.add(canonical);n+=1
 r={'level':3,'tiles':len(P),'cells':len(owner),'complete_vertices':n,'distinct_complete_star_types':len(seen),'all_in_proved_closure':True}
 (BASE/'vertex-star-direct-replay.json').write_text(json.dumps(r,indent=2)+'\n');print(r)
if __name__=='__main__':main()
