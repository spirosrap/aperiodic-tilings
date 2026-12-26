"""Collect the exact source dependency closure of the checked final theorem."""
import argparse,hashlib,json,re,subprocess,tarfile,io,pathlib
P=pathlib.Path
p=argparse.ArgumentParser();p.add_argument('--lean',required=True);p.add_argument('out',type=P);a=p.parse_args()
base=P.cwd(); dirs=['.','frame-closure','u-rows','upr-geometry','sparse-cases','pr-rows','forward-shards','forward-dell','forward-tail','reverse-lean']; records={}; external=set(); visiting=set()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def visit(mod):
 if mod in records or mod in external:return
 assert mod not in visiting,mod
 rel=P(*mod.split('.')); candidates=[base/d/rel.with_suffix('.lean') for d in dirs]; source=next((q for q in candidates if q.with_suffix('.olean').exists() and q.exists()),None)
 if source is None:
  # Only Lean's standard library is external.
  assert mod=='Std' or mod.startswith(('Std.','Lean.','Init.')),mod
  external.add(mod);return
 visiting.add(mod)
 deps=[]
 for ln in source.read_text().splitlines():
  if ln.startswith('import '):deps.extend(ln.split()[1:])
 for dep in deps:visit(dep)
 records[mod]={'path':str(source.relative_to(base)), 'sha256':sha(source), 'built_olean_sha256':sha(source.with_suffix('.olean')), 'deps':deps}
 visiting.remove(mod)
visit('Existence')
manifest={'toolchain':subprocess.check_output([a.lean,'--version'],text=True).strip(),'target':'Existence','theorem':'F129.Geometry.F129_marked_aperiodic','module_count':len(records),'external':sorted(external),'modules':records}
with tarfile.open(a.out,'w:gz') as tar:
 for mod,r in records.items():tar.add(base/r['path'],arcname=r['path'])
 b=json.dumps(manifest,indent=2).encode();t=tarfile.TarInfo('proof-manifest.json');t.size=len(b);tar.addfile(t,io.BytesIO(b))
print(json.dumps({k:v for k,v in manifest.items() if k!='modules'},indent=2));print('sha256',sha(a.out))
