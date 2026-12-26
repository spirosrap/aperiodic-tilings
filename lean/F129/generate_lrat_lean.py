"""Emit literal DIMACS and RUP-only LRAT data for kernel checking.
No native_decide. LRAT actions with RAT hints are rejected by this generator.
"""
from pathlib import Path
import argparse
here=Path(__file__).resolve().parent
def litlist(xs):return '['+','.join(map(str,xs))+']'
def arr(xs):return '#'+litlist(xs)
def main():
 p=argparse.ArgumentParser();p.add_argument('out',type=Path);a=p.parse_args()
 a.out.mkdir(parents=True,exist_ok=True)
 for f in sorted((here/'upr-sat').glob('*.cnf')):
  name=f.stem.replace('-','_')
  clauses=[];header=None
  for line in f.read_text().splitlines():
   x=line.split()
   if not x or x[0]=='c':continue
   if x[0]=='p':header=list(map(int,x[2:]));continue
   c=list(map(int,x));assert c[-1]==0 and 0 not in c[:-1];clauses.append(c[:-1])
  assert header[1]==len(clauses)
  acts=[]
  proof=f.with_suffix('.lrat')
  for line in proof.read_text().splitlines():
   x=line.split()
   if not x or x[0]=='c':continue
   id=int(x[0])
   if x[1]=='d':
    z=list(map(int,x[2:]));assert z[-1]==0
    acts.append('.del '+arr(z[:-1]))
   else:
    z=list(map(int,x[1:]));i=z.index(0);lits=z[:i];hints=z[i+1:-1]
    assert z[-1]==0 and all(k>0 for k in hints)
    acts.append(('.addRup '+str(id)+' '+arr(lits)+' ' if lits else '.addEmpty '+str(id)+' ')+arr(hints))
  module='LRAT_'+name
  s='''import LRATBase
set_option warningAsError true
set_option maxRecDepth 32768
set_option maxHeartbeats 0
namespace F129.SAT
open Std.Sat
open Std.Tactic.BVDecide.LRAT
'''+f'def {name}_clauses : List (List Int) := [\n  '+',\n  '.join(map(litlist,clauses))+f'''
]
def {name}_proof : Array IntAction := #[
  '''+',\n  '.join(acts)+f'''
]
theorem {name}_checked : check {name}_proof (cnfOfDimacs {name}_clauses) = true := by decide +kernel
theorem {name}_unsat : (cnfOfDimacs {name}_clauses).Unsat :=
  verified_unsat {name}_clauses {name}_proof {name}_checked
#print axioms {name}_checked
#print axioms {name}_unsat
end F129.SAT
'''
  (a.out/(module+'.lean')).write_text(s)
if __name__=='__main__':main()
