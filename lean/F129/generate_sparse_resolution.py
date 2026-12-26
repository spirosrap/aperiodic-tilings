#!/usr/bin/env python3
"""Translate RUP hints to explicit resolution proofs (not trusted SAT results).
Each derived clause uses Lean resolution_sound + exact kernel-checked lists.
The final theorem excludes satisfaction of the exact input DIMACS clauses.
"""
import argparse
from pathlib import Path
here=Path(__file__).resolve().parent
def litlist(xs):return '['+','.join(map(str,xs))+']'
def unique(xs):return list(dict.fromkeys(xs))
def loadcnf(f):
 clauses=[];head=None
 for line in f.read_text().splitlines():
  x=line.split()
  if not x or x[0]=='c':continue
  if x[0]=='p':head=list(map(int,x[2:]));continue
  c=list(map(int,x));assert c[-1]==0 and 0 not in c[:-1];clauses.append(c[:-1])
 assert head and len(clauses)==head[1]
 return clauses
def derive(f,output):
 base=loadcnf(f);B=len(base);db={i+1:c for i,c in enumerate(base)}
 name=f.stem.replace('-','_');used=set();proofs=[];final=None;steps_count=0
 def ref(k):
  if k<=B:used.add(k);return f'base_{k} h'
  return f'learn_{k} h'
 for line in f.with_suffix('.lrat').read_text().splitlines():
  a=line.split()
  if not a or a[0]=='c':continue
  id=int(a[0])
  if a[1]=='d':
   for k in map(int,a[2:-1]):db.pop(k,None)
   continue
  z=list(map(int,a[1:]));s=z.index(0);target=z[:s];hints=z[s+1:-1]
  assert z[-1]==0 and all(v>0 for v in hints)
  assert all(-v not in target for v in target),('tautology',id)
  assigned={abs(l):-l for l in target};propagated=[];conflict=None
  for hid in hints:
   c=db[hid]
   if any(assigned.get(abs(l))==l for l in c):continue
   un=unique(l for l in c if abs(l) not in assigned)
   if not un:conflict=hid;break
   assert len(un)==1,(id,hid,un)
   l=un[0];assigned[abs(l)]=l;propagated.append((l,hid))
  assert conflict is not None,(id,target)
  current=db[conflict];steps=[];n=0
  for l,hid in reversed(propagated):
   if -l not in current:continue
   reason=db[hid]
   result=unique([x for x in current if x!=-l]+[x for x in reason if x!=l])
   steps.append((-l,reason,hid))
   current=result;n+=1
  assert set(current)<=set(target),(id,current,target)
  raw='['+','.join(f'({l},{litlist(reason)})' for l,reason,hid in steps)+']'
  refs='[\n    '+',\n    '.join(f'⟨({l},{litlist(reason)}), by decide, {ref(hid)}⟩' for l,reason,hid in steps)+'\n  ]'
  source=litlist(db[conflict])
  proofs.append(f"""def raw_{id} : List (Int × List Int) := {raw}
theorem raw_{id}_check : (foldResolve {source} raw_{id}).all ({litlist(target)} : List Int).contains = true := by decide +kernel
theorem learn_{id} {{a : Nat → Bool}} (h : FormulaSat a base) : ClauseSat a {litlist(target)} := by
  let certs : List (CertifiedStep a) := {refs}
  have he : certs.map Subtype.val = raw_{id} := rfl
  have hs := certified_fold_sound {source} ({ref(conflict)}) certs
  rw [he] at hs
  exact weaken raw_{id}_check hs
""")
  db[id]=target;steps_count+=n
  if not target:final=id;break
 assert final is not None
 pre=f'''import FoldResolution
set_option warningAsError true
set_option maxRecDepth 32768
set_option maxHeartbeats 0
namespace F129.Resolution.{name}
'''
 sparseIDs=sorted(used)
 sparse=[base[i-1] for i in sparseIDs]
 sparseIndex={id:i for i,id in enumerate(sparseIDs)}
 blocksize=64
 blocks=[]
 for j in range(0,len(sparse),blocksize):
  bn=f"block_{j//blocksize:03d}";blocks.append(bn)
  pre+=f"def {bn} : List (List Int) := [\n  "+",\n  ".join(map(litlist,sparse[j:j+blocksize]))+"\n]\n"
 pre+="def blocks : List (List (List Int)) := ["+",".join(blocks)+"]\n"
 pre+="def base : List (List Int) := blocks.flatten\n"
 pre+="def baseIDs : List Nat := "+litlist(sparseIDs)+"\n"
 facts=[]
 for id in sorted(used):
  i,j=divmod(sparseIndex[id],blocksize)
  facts.append(f"theorem base_{id} {{a : Nat → Bool}} (h : FormulaSat a base) : ClauseSat a {litlist(base[id-1])} :=\n  base_block h {i} (by decide) {j} (by decide)")
 post=f'''
theorem unsat (a : Nat → Bool) : ¬ FormulaSat a base := by
  intro h
  exact empty_false (learn_{final} h)
#print axioms unsat
end F129.Resolution.{name}
'''
 output.write_text(pre+'\n'.join(facts)+'\n'+'\n\n'.join(proofs)+post)
 print(name,'base',B,'base facts',len(used),'learned',len(proofs),'resolution steps',steps_count,'bytes',output.stat().st_size)
def main():
 p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--case');a=p.parse_args()
 a.out.mkdir(parents=True,exist_ok=True)
 fs=sorted((here/'upr-sat').glob('*.cnf'))
 for f in fs:
  if a.case and f.stem!=a.case:continue
  derive(f,a.out/('Sparse_'+f.stem.replace('-','_')+'.lean'))
if __name__=='__main__':main()
