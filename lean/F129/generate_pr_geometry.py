"""Map exact used Pr CNF clauses to proof-bearing geometry constructors.
Lean checks each constructor, the whole sparse clause-list equality and
coverage of every relevant child. Python tags are not trusted."""
import argparse,gzip,json,re,runpy
from pathlib import Path
here=Path(__file__).resolve().parent
D=json.loads(gzip.decompress((here/'upr-geometry/geometry.json.gz').read_bytes()))
m=runpy.run_path(str(here/'u_pr_cnf.py')); P=m['P']; root=m['root']; kids=m['kids']; families=m['families']; compose=m['compose']; inverse=m['inverse']
def ref(k):
 a,b=divmod(k,64);return f'gc{a:03d}_pick ⟨{b},by decide⟩'
def pt(c):return '⟨'+','.join(map(str,c))+'⟩'
def pose(c):return '⟨'+pt(c[0])+','+pt(c[1])+'⟩'
def ids(a):return '['+','.join(map(str,a))+']'
def tags(k):
 f=families[k]; c=f[0]; n=129; t=[]; deps=set(); targets=[]
 def base(side):
  offset=129*side
  for z,ii in enumerate(D['coverers']):t.append(('hit',side,z,[i+offset for i in ii]))
  for z,(i,j,r) in enumerate(D['first']):t.append(('conflict',side,z,[-i-offset,-j-offset]))
 base(0)
 for j,b,r in D['bad'][k]:t.append(('bad',j,b,r,[-j]))
 if k:
  j=P.index(c)+1;t.append(('unit',0,j,[j]));j=P.index(inverse(c))+1;t.append(('unit',1,j,[129+j]));base(1)
  for i,j,r in D['cross'][k]:t.append(('cross',i,j,r,[-i,-129-j]))
  n=258
 right={compose(c,p):j+1 for j,p in enumerate(P)} if k else {}
 flags=[]
 for b in f:
  if b==root or b==c:continue
  n+=1;flags.append(n);targets.append((n,b))
  if b in P:
   j=P.index(b)+1;t.append(('missing',n,0,j,[-n,-j]))
  if b in right:
   j=right[b];t.append(('missing',n,1,j,[-n,-129-j]))
 t.append(('some',flags,flags))
 return t,targets

def generate(k,out,sparse):
 name=f'PrGeom{k:02d}'; ns=f'Pr_{k:02d}'; sf=sparse/f'Sparse_Pr_{k:02d}.lean'; ss=sf.read_text(); used=list(map(int,re.search(r'def baseIDs : List Nat := \[(.*?)\]',ss).group(1).split(',')))
 t,targets=tags(k); raw=[list(map(int,l.split()))[:-1] for l in (here/'upr-sat'/f'Pr-{k:02d}.cnf').read_text().splitlines()[1:]]
 assert [r[-1] for r in t]==raw
 imports={'PrBridge',f'Sparse_Pr_{k:02d}'}; expr=[]; second='true' if k else 'false'; a=f'slot {130+k}'; arg=f'({a}) {second} targets'; sb=lambda s:'true' if s else 'false'; hs=lambda s:'(Or.inr rfl)' if s else '(Or.inl rfl)'
 for id in used:
  tag,*vals,lits=t[id-1]
  if tag=='hit':
   side,z=vals; bn,idx=divmod(z,4); imports.add(f'UH{bn:02d}'); expr.append(f'PrClause.hit {arg} {sb(side)} {hs(side)} (uh{bn:02d}[{idx}]\'(by decide)) (by decide)')
  elif tag=='conflict':
   side,z=vals; bn,idx=divmod(z,64);imports.add(f'UC{bn:02d}');expr.append(f'PrClause.conflict {arg} {sb(side)} {hs(side)} (uc{bn:02d}[{idx}]\'(by decide))')
  elif tag=='bad':
   j,b,r=vals;imports.add(f'GC{r//64:03d}');expr.append(f'PrClause.bad {arg} ⟨{j},{130+b},{ref(r)}⟩ (by decide +kernel)')
  elif tag=='unit':
   side,j=vals;expr.append(f'PrClause.unit ({a}) targets {sb(side)} {j} (by decide) (by decide +kernel)')
  elif tag=='cross':
   i,j,r=vals;imports.add(f'GC{r//64:03d}');expr.append(f'PrClause.cross ({a}) targets {i} {j} (by decide) (by decide) ({ref(r)}) (by decide +kernel) (by decide)')
  elif tag=='missing':
   flag,side,j=vals;expr.append(f'PrClause.missing {arg} {flag} (by decide) {sb(side)} {hs(side)} {j} (by decide) (by decide +kernel)')
  elif tag=='some':
   flags,=vals;expr.append(f'PrClause.some {arg} {ids(flags)} (by decide +kernel)')
  else:raise ValueError(tag)
 text='\n'.join(f'import {i}' for i in sorted(imports))+'\nset_option warningAsError true\nset_option maxRecDepth 32768\nset_option maxHeartbeats 0\nnamespace F129.Geometry.'+name+'\nopen F129.Resolution\n'
 text+='def targets : List (Nat × Pose) := ['+','.join(f'({i},{pose(b)})' for i,b in targets)+']\n'
 chunks=[]
 for start in range(0,len(expr),32):
  bn=f'block_{start//32:02d}';chunks.append(bn);text+=f'def {bn} : List (PrClause ({a}) {second} targets) := [\n  '+',\n  '.join(expr[start:start+32])+'\n]\n'
 text+=f'def allClauses := [{",".join(chunks)}].flatten\n'
 text+=f'''theorem clauseEq : allClauses.map PrClause.lits = {ns}.base := by decide +kernel
theorem coverage : PrCoverageCheck ({a}) {second} targets = true := by decide +kernel
theorem verified : PrPresent ({a}) := prCase_present _ _ _ allClauses (by rw [clauseEq]; exact {ns}.unsat) coverage
#print axioms verified
end F129.Geometry.{name}
'''
 (out/(name+'.lean')).write_text(text);return name
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=Path);ap.add_argument('sparse',type=Path);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);names=[generate(k,a.out,a.sparse) for k in range(16)]
 (a.out/'manifest.json').write_text(json.dumps({'modules':names},indent=2)+'\n')
 text='\n'.join('import '+n for n in names)+'\nset_option warningAsError true\nnamespace F129.Geometry\n'
 text+='theorem allPrRoles : ∀ a, a ∈ children → PrPresent a := by\n  intro a ha\n  change a ∈ [slot 130,slot 131,slot 132,slot 133,slot 134,slot 135,slot 136,slot 137,slot 138,slot 139,slot 140,slot 141,slot 142,slot 143,slot 144,slot 145] at ha\n  simp only [List.mem_cons,List.not_mem_nil,or_false] at ha\n  rcases ha with '+ '|'.join(['rfl']*16)+'\n'+''.join(f'  · exact PrGeom{k:02d}.verified\n' for k in range(16))
 text+='theorem F129_Pr {T : Tiling} (h : RegisteredLegal T) :\n    ∀ x p, T x → F129.Compatible (registeredRules T) x p →\n      T ((registeredRules T).center p) → ∀ y, (registeredRules T).child p y →\n        y = x ∨ y = (registeredRules T).center p ∨\n        (registeredRules T).observed x y ∨ (registeredRules T).observed ((registeredRules T).center p) y := registered_Pr_from_roles allPrRoles h\n#print axioms F129_Pr\nend F129.Geometry\n';(a.out/'PrConcrete.lean').write_text(text)
