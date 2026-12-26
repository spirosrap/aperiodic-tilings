"""Clean standalone replay of the final F129 theorem from its exact source bundle.
Requires Python 3 and the recorded Lean 4.36.0 toolchain (Std only). No solver,
Python geometry finder, network, native_decide, or prebuilt project oleans.
"""
import argparse,concurrent.futures,hashlib,json,os,pathlib,re,subprocess,tarfile,time
P=pathlib.Path
p=argparse.ArgumentParser();p.add_argument('bundle',type=P);p.add_argument('work',type=P);p.add_argument('--lean',required=True);p.add_argument('--workers',type=int,default=2);p.add_argument('--timeout',type=int,default=1800);a=p.parse_args()
work=a.work.resolve();work.mkdir(parents=True,exist_ok=False);logs=work/'logs';logs.mkdir()
with tarfile.open(a.bundle,'r:gz') as tar:
 for m in tar.getmembers():
  assert m.isfile() and not P(m.name).is_absolute() and '..' not in P(m.name).parts,m.name
  dest=work/m.name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(tar.extractfile(m).read())
manifest=json.loads((work/'proof-manifest.json').read_text());mods=manifest['modules'];version=subprocess.check_output([a.lean,'--version'],text=True).strip()
assert 'version 4.36.0' in version and '611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9' in version,version
for mod,r in mods.items():assert hashlib.sha256((work/r['path']).read_bytes()).hexdigest()==r['sha256'],mod
paths=sorted({str((work/r['path']).parent) for r in mods.values()});env=dict(os.environ, LEAN_PATH=os.pathsep.join(paths));allowed={'propext','Classical.choice','Quot.sound'}
def one(mod):
 r=mods[mod];src=work/r['path'];out=src.with_suffix('.olean');start=time.monotonic()
 q=subprocess.run([a.lean,'-j','1','-o',str(out),str(src)],cwd=work,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=a.timeout)
 (logs/(mod+'.log')).write_text(q.stdout)
 axioms=re.findall(r'depends on axioms: \[([^\]]*)\]',q.stdout)
 ok=q.returncode==0 and out.is_file() and all(set(x.split(', '))<=allowed for x in axioms) and 'sorryAx' not in q.stdout
 if not ok:raise RuntimeError(f'{mod}: see {logs/(mod+".log")}')
 return {'module':mod,'seconds':round(time.monotonic()-start,2),'axiom_reports':len(axioms),'source_sha256':r['sha256'],'olean_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
started=time.monotonic();todo=set(mods);done={};running={}
with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
 while todo or running:
  ready=sorted(x for x in todo if all(d not in mods or d in done for d in mods[x]['deps']))
  for x in ready[:max(0,a.workers-len(running))]:
   todo.remove(x);running[pool.submit(one,x)]=x
  assert running,'dependency cycle'
  fs,_=concurrent.futures.wait(running,return_when=concurrent.futures.FIRST_COMPLETED)
  for f in fs:
   x=running.pop(f);done[x]=f.result();print(f'{len(done)}/{len(mods)} {x} PASS {done[x]["seconds"]}s',flush=True)
   (work/'replay-progress.json').write_text(json.dumps(done,indent=2)+'\n')
final=(logs/(manifest['target']+'.log')).read_text();assert manifest['theorem'] in final and 'depends on axioms: [propext, Classical.choice, Quot.sound]' in final, final
result={'status':'pass','modules':len(done),'seconds':round(time.monotonic()-started,2),'theorem':manifest['theorem'],'toolchain':version,'final_log':final}
(work/'replay-result.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
