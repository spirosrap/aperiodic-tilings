#!/usr/bin/env python3
"""Periodic full registered L1 tiling, obtained by inflating a bare chair
translation tiling and subdividing each superchair with F129.
Exact finite quotient and all face contacts checked directly.
"""
import collections,itertools,json,runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
v=runpy.run_path(str(ROOT/'experiments/verify_ariadne_unmarked_parent.py'))
I,Z,act,add,sub,cells,skin,rel,sha=(v[k] for k in 'I Z act add sub cells skin rel sha'.split())
BASE=ROOT/'evidence/ariadne-panel-key-pilot'
def f(x):return sum((1<<i)*a for i,a in enumerate(x))%15
def index(x):assert all(a%2 for a in x);return tuple((a-1)//2 for a in x)
def residue(x):
 y=index(x);p=tuple(a%2 for a in y);return p,f(tuple((a-b)//2 for a,b in zip(y,p)))
def lattice(t):return all(x%2==0 for x in t) and f(tuple(x//2 for x in t))==0
def main():
 fn=BASE/'round-0/language.json';L={tuple(map(tuple,p)) for p in json.loads(fn.read_text())['accepted_poses']}
 table=json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/frame-table.json').read_text())
 K=[(I,(1,)*4)]+[(tuple((1-2*b)*(int(j)+1) for b,j in zip(u,table[''.join(map(str,u))])),tuple(4*b for b in u)) for u in itertools.product((0,1),repeat=4) if not all(u)]
 own={}
 for j,p in enumerate(K):
  for x in cells(p):
   r=residue(x);assert r not in own;own[r]=(j,x)
 assert set(own)==set(itertools.product(itertools.product((0,1),repeat=4),range(15)))
 contacts=set();outer=0;inner=0
 for i,p in enumerate(K):
  for x in skin(cells(p)):
   j,y=own[residue(x)];d=sub(x,y);assert all(z%2==0 for z in d);t=tuple(z//2 for z in d);assert lattice(t)
   q=(K[j][0],add(K[j][1],t));assert q!=p and x in cells(q) and not cells(p)&cells(q)
   rp=rel(p,q);assert rp in L,(i,j,t,rp);contacts.add((i,j,t,rp))
   if t==Z:inner+=1
   else:outer+=1
 atlas=json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/atlas-output.json').read_text())
 Pstar={tuple(map(tuple,p)) for p in atlas['closure'][-1]['poses']};assert len(Pstar)==129
 original_missing=sorted({rp for i,j,t,rp in contacts if rp not in Pstar});assert original_missing
 profile=json.loads((BASE/'panel-profiles.json').read_text());Lraw={tuple(map(tuple,p)) for p in profile['accepted_poses']};assert len(Lraw)==1896 and L<=Lraw
 # Every unit cell is uniquely owned modulo 2 ker(f); every face contact
 # is represented in this complete quotient, hence all lattice copies legal.
 # Independent lattice generators (index 240): 30e0 and 2(e_i - 2^i e0).
 periods=[(30,0,0,0)]+[tuple(-2*(1<<i) if j==0 else 2 if j==i else 0 for j in range(4)) for i in range(1,4)]
 assert all(lattice(t) for t in periods)
 r={'status':'verified_full_periodic_registered_L1_tiling','input_sha256':sha(fn),'children':K,'fundamental_cells':len(own),'period_generators':periods,'directed_panel_contacts':inner+outer,'internal_panels':inner,'external_panels':outer,'distinct_directed_tile_contacts':len(contacts),'contacts':sorted(contacts),'original_F129_forbidden_distinct_contacts':len(original_missing),'original_F129_first_forbidden':original_missing[0],'scope':'Exact full periodic tiling of the relaxed registered L1 and L. Refutes aperiodicity of independent complementary panel profile language preserving P0, provided aligned local pairs match. Not a periodic tiling of original F129, and not an impossibility theorem for other geometric design families.'}
 (BASE/'relaxed-periodic-witness.json').write_text(json.dumps(r,indent=2)+'\n')
 print({k:v for k,v in r.items() if k!='contacts'})
if __name__=='__main__':main()
