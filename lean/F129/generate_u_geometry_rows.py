"""Generate exact U rows from checked root certificates; no solver trust."""
import argparse,gzip,json
from pathlib import Path
here=Path(__file__).resolve().parent
D=json.loads(gzip.decompress((here/'upr-geometry/geometry.json.gz').read_bytes()))
def ref(k):
 a,b=divmod(k,64);return f'gc{a:03d}_pick ⟨{b},by decide⟩'
def pt(c):return '⟨'+','.join(map(str,c))+'⟩'
def ids(a):return '['+','.join(map(str,a))+']'
def write(out,name,body,cs):
 imports='\n'.join(f'import GC{k:03d}' for k in sorted({i//64 for i in cs}))
 (out/(name+'.lean')).write_text('import UGeometryRows\n'+imports+'\nset_option warningAsError true\nset_option maxRecDepth 32768\nset_option maxHeartbeats 0\nnamespace F129.Geometry\n'+body+f'\n#print axioms {name.lower()}\nend F129.Geometry\n')
def main(out):
 out.mkdir(parents=True,exist_ok=True); names=[]
 for k in range(0,len(D['skin']),4):
  name=f'UH{k//4:02d}'; b=name.lower(); names.append(name)
  body=f'def {b} : List CheckedHit := [\n'+',\n'.join(f'  ⟨({pt(c)},{ids(ii)}),by decide +kernel⟩' for c,ii in zip(D['skin'][k:k+4],D['coverers'][k:k+4]))+'\n]\n'
  write(out,name,body,[])
 for k in range(0,len(D['first']),64):
  name=f'UC{k//64:02d}'; b=name.lower(); names.append(name); batch=D['first'][k:k+64]
  body=f'def {b} : List CheckedConflict := [\n'+',\n'.join(f'  ⟨({i},{j},{ref(c)}),by decide +kernel⟩' for i,j,c in batch)+'\n]\n'
  write(out,name,body,[c for i,j,c in batch])
 for k,(br,gr) in enumerate(zip(D['bad'],D['good'])):
  name=f'UR{k:02d}'; b=name.lower(); names.append(name)
  body=f'def {b}_raw : RoleRow := ⟨{130+k},[\n'+',\n'.join(f'  ⟨{i},{130+j},{ref(c)}⟩' for i,j,c in br)+'],[\n'+',\n'.join(f'  ⟨{i},['+','.join(ref(c) for c in cs)+']⟩' for i,cs in gr)+f']⟩\ndef {b} : CheckedRole := ⟨{b}_raw, by decide +kernel⟩\n'
  write(out,name,body,[c for i,j,c in br]+[c for i,cs in gr for c in cs])
 (out/'manifest.json').write_text(json.dumps({'modules':names},indent=2)+'\n')
 hnames=[n.lower() for n in names if n.startswith('UH')]; cnames=[n.lower() for n in names if n.startswith('UC')]; rnames=[n.lower() for n in names if n.startswith('UR')]
 (out/'UConcrete.lean').write_text('import UAssemble\n'+'\n'.join(f'import {n}' for n in names)+"\nimport FormulaSelection\nimport Sparse_U_missing\nimport Sparse_U_multiple\nset_option warningAsError true\nset_option maxRecDepth 65536\nset_option maxHeartbeats 0\nnamespace F129.Geometry\nopen F129.Resolution\n"+f'def uhits : List CheckedHit := [{",".join(hnames)}].flatten\ndef uclashes : List CheckedConflict := [{",".join(cnames)}].flatten\ndef uroles : List CheckedRole := [{",".join(rnames)}]\n'+"""theorem uflags_ok : flagsOf uroles = slots := by decide +kernel
theorem ubounds_ok : boundsCheck (hitsOf uhits) (clashesOf uclashes) = true := by decide +kernel
theorem urolebounds_ok : roleBoundsCheck (rolesOf uroles) = true := by decide +kernel
theorem uunique_ok : uniqueFlagsCheck (rolesOf uroles) = true := by decide +kernel
def f129UData : UData := assembleU uhits uclashes uroles uflags_ok ubounds_ok urolebounds_ok uunique_ok
def ubase := coverFormula f129UData.hit f129UData.clash
def missingFormula := ubase ++ (f129UData.roles.map Prod.snd).map positiveClause
def multipleFormula := ubase ++ roleImplications f129UData.roles ++ atLeastTwo f129UData.roles
theorem missingSelection : U_missing.base = selectClauses missingFormula U_missing.baseIDs := by decide +kernel
theorem multipleSelection : U_multiple.base = selectClauses multipleFormula U_multiple.baseIDs := by decide +kernel
theorem F129_U {T : Tiling} (h : RegisteredLegal T) (x : Pose) (hx : T x) :
    ∃ p, F129.Compatible (registeredRules T) x p ∧
      ∀ q, F129.Compatible (registeredRules T) x q → q = p :=
  f129UData.U (selected_unsat _ _ _ missingSelection U_missing.unsat)
    (selected_unsat _ _ _ multipleSelection U_multiple.unsat) h x hx
#print axioms F129_U
end F129.Geometry
""")
 print(len(names), 'modules')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('out',type=Path);main(p.parse_args().out)
