"""Generate exact SAT instances for the marked F129 local U/Pr premises.
DIMACS variable i+1 names pstar[i]. Solver proof is not trusted until checked
in Lean, and the formula-to-geometry bridge must independently be proved.
"""
import argparse,itertools,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from experiments.f129_global_bridge_audit import compose,inverse,relative,cells,boundary
here=Path(__file__).resolve().parent
e=here.parents[1]/'evidence'/'f129-global-bridge-2026-12-26'
table=json.loads((e/'frame-table.json').read_text())
atlas=json.loads((e/'atlas-output.json').read_text())
root=((1,2,3,4),(0,0,0,0))
kids=[((1,2,3,4),(1,1,1,1))]
for v in itertools.product((0,1),repeat=4):
 if all(v):continue
 kids.append((tuple((1-2*b)*(int(a)+1) for a,b in zip(table[''.join(map(str,v))],v)),tuple(4*b for b in v)))
P=[(tuple(g),tuple(t)) for g,t in atlas['closure'][-1]['poses']]
S=set(P);N=len(P);assert N==129
def legal(a,b):
 if a==b:return True
 if cells(a)&cells(b):return False
 return not boundary(a)&cells(b) or relative(a,b) in S
skin=sorted(boundary(root))
coverers=[[i+1 for i,p in enumerate(P) if c in cells(p)] for c in skin]
conflicts=[[-i-1,-j-1] for i in range(N) for j in range(i+1,N) if not legal(P[i],P[j])]
base=coverers+conflicts
families=[[relative(a,b) for b in kids] for a in kids]
bad=[[j+1 for j,p in enumerate(P) if any(not legal(c,p) for c in fam)] for fam in families]
assert all(all(legal(root,c) for c in f) for f in families)
def generate():
 yield 'U-missing',N,base+bad
 roles=[N+i+1 for i in range(16)]
 roleclauses=[[-r,-j] for r,b in zip(roles,bad) for j in b]
 atleast2=[[r for r in roles if r!=omit] for omit in roles]
 yield 'U-multiple',N+16,base+roleclauses+atleast2
 for k,f in enumerate(families):
  center=f[0]
  clauses=list(base)+[[-j] for j in bad[k]]
  if k==0:
   # E' equals E for the same distinguished centre.
   right={}
   n=N
  else:
   assert center in P and inverse(center) in P
   clauses += [[P.index(center)+1],[N+P.index(inverse(center))+1]]
   clauses.extend([[v+N if v>0 else v-N for v in cl] for cl in base])
   transformed=[compose(center,p) for p in P]
   clauses += [[-i-1,-N-j-1] for i,p in enumerate(P) for j,q in enumerate(transformed) if not legal(p,q)]
   right={p:N+j+1 for j,p in enumerate(transformed)}
   n=2*N
  flags=[]
  for c in f:
   if c==root or c==center: continue
   n+=1;flags.append(n)
   if c in P:clauses.append([-n,-P.index(c)-1])
   if c in right:clauses.append([-n,-right[c]])
  clauses.append(flags)
  yield 'Pr-%02d'%k,n,clauses
def main():
 p=argparse.ArgumentParser();p.add_argument('out',type=Path);a=p.parse_args()
 a.out.mkdir(parents=True,exist_ok=True)
 meta=[]
 for name,n,cls in generate():
  with (a.out/(name+'.cnf')).open('w') as f:
   f.write(f'p cnf {n} {len(cls)}\n')
   f.writelines(' '.join(map(str,c))+' 0\n' for c in cls)
  meta.append({'name':name,'vars':n,'clauses':len(cls)})
 (a.out/'manifest.json').write_text(json.dumps({'distinct_exterior_cells':len(skin),'base_conflicts':len(conflicts),'base_clauses':len(base),'cases':meta},indent=2)+'\n')
 print(json.dumps(meta))
if __name__=='__main__': main()
