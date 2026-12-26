#!/usr/bin/env python3
"""Derive full geometric-parent presence from the checked unmarked U.
Independent cell-centre normalization: no finder or SAT generator imported.
"""
import itertools,json,runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
v=runpy.run_path(str(ROOT/'experiments/verify_ariadne_unmarked_parent.py'))
I,Z,B,act,add,sub,comp,inv,cells,skin,sha=(v[k] for k in 'I Z B act add sub comp inv cells skin sha'.split())
B=frozenset(B)
BASE=ROOT/'evidence/ariadne-panel-key-pilot'
def transform(p,c):
 g,t=p
 return frozenset(add(act(g,x),tuple(2*x for x in t)) for x in c)
def families():
 table=json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/frame-table.json').read_text())
 K=[(I,(1,)*4)]+[(tuple((1-2*b)*(int(j)+1) for b,j in zip(u,table[''.join(map(str,u))])),tuple(4*b for b in u)) for u in itertools.product((0,1),repeat=4) if not all(u)]
 groups={}
 for s in itertools.permutations(I):
  con=[comp(comp((s,Z),p),(inv(s),Z)) for p in K];cs=[cells(p) for p in con]
  for a in con:
   gi=inv(a[0]);at=tuple(2*x for x in a[1]);norm=lambda c:frozenset(act(gi,sub(x,at)) for x in c)
   f=frozenset(map(norm,cs));groups.setdefault(f,set()).add(norm(cs[0]))
 assert len(groups)==16 and all(len(cs)==1 for cs in groups.values())
 return {f:next(iter(cs)) for f,cs in groups.items()}
def compatible(a,b):return not a&b or a==b
def main():
 fn=BASE/'round-0/language.json';L={tuple(map(tuple,p)) for p in json.loads(fn.read_text())['accepted_poses']};G=families();out=[]
 for i,(F,C) in enumerate(G.items()):
  assert B in F and C in F and all(c==C or c&skin(C) for c in F)
  near={c for c in F if c==B or c&skin(B)}
  assert C in near and all(c==C or c&skin(C) for c in near)
  marks=[p for p in sorted(L|{(I,Z)}) if cells(p)==C]
  assert len(marks)==(1 if C==B else 12)
  for p in marks:
   possibilities=[]

   for h in G:
    H=frozenset(transform(p,c) for c in h)
    if all(compatible(a,b) for a in near for b in H): possibilities.append(H)
   assert possibilities==[F],(i,p,len(possibilities))
  # Deliberately omit the near-root information: the center alone cannot determine its parent.
  p=marks[0];assert sum(C in frozenset(transform(p,c) for c in h) for h in G)==16
  out.append({'family':i,'near_root_children':len(near),'center_frames':len(marks),'unique_center_family_matches_root':True})
 r={'input_language_sha256':sha(fn),'families':len(G),'root_center_cases':sum(x['center_frames'] for x in out),'family_comparisons':16*sum(x['center_frames'] for x in out),'details':out,'broken_control':'With center support only, all 16 families survive.','scope':'Conditional on geometric U in L1, every compatible geometric parent has all 16 children in any full registered L1 tiling.'}
 (BASE/'geometric-pr-check.json').write_text(json.dumps(r,indent=2)+'\n');print(r)
if __name__=='__main__':main()
