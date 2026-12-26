"""Replay exact resolution certificates, one formula per Lean module."""
import argparse,concurrent.futures,hashlib,json,os,pathlib,re,subprocess,time
P=pathlib.Path
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic(path,data):
 t=path.with_suffix('.tmp');t.write_text(json.dumps(data,indent=2)+'\n');t.replace(path)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--lean',required=True);ap.add_argument('--workers',type=int,default=2,choices=[1,2]);ap.add_argument('--timeout',type=int,default=900);ap.add_argument('cases',nargs='+');a=ap.parse_args()
 root=P.cwd();out=root/'sparse-cases';out.mkdir(exist_ok=True)
 lock=out/'active.lock';fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600);os.write(fd,str(os.getpid()).encode());os.close(fd)
 try:
  inputs={n:sha(root/n) for n in ('ResolutionBase.lean','ResolutionBase.olean','FoldResolution.lean','FoldResolution.olean')}
  def run(name):
   src=out/(name+'.lean');log=out/(name+'.log');ole=out/(name+'.olean');receipt=out/(name+'.json');source=sha(src)
   if receipt.exists() and ole.exists():
    r=json.loads(receipt.read_text())
    if r['status']=='pass' and r['inputs']==inputs and r['source_sha']==source and r['olean_sha']==sha(ole):return r
   t=time.monotonic();env=dict(os.environ,LEAN_PATH=str(root)+':'+str(out))
   try:
    q=subprocess.run([a.lean,'-j','2','-o',str(ole),str(src)],cwd=root,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=a.timeout)
    msg=q.stdout;rc=q.returncode
    axioms=re.findall(r'depends on axioms: \[([^\]]*)\]',msg)
    valid=len(axioms)==1 and all(set(x.split(', '))<={'propext','Classical.choice','Quot.sound'} for x in axioms)
    status='pass' if rc==0 and valid and ole.exists() and 'sorryAx' not in msg else 'failed'
   except subprocess.TimeoutExpired as e:
    msg=e.stdout or ''
    if isinstance(msg,bytes):msg=msg.decode(errors='replace')
    msg+='\nTIMEOUT\n';status='timeout';rc=124
   log.write_text(msg)
   r={'name':name,'status':status,'seconds':round(time.monotonic()-t,2),'returncode':rc,'inputs':inputs,'source_sha':source,'olean_sha':sha(ole) if status=='pass' else None}
   atomic(receipt,r);return r
  with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
   for f in concurrent.futures.as_completed([pool.submit(run,n) for n in a.cases]):
    r=f.result();print(r['name'],r['status'],r['seconds'],flush=True)
  rr=[json.loads((out/(n+'.json')).read_text()) for n in a.cases]
  summary={'listed':a.cases,'pass':sum(r['status']=='pass' for r in rr),'failed':[r['name'] for r in rr if r['status']=='failed'],'timeout':[r['name'] for r in rr if r['status']=='timeout']}
  atomic(out/'summary.json',summary);print(summary,flush=True)
 finally:lock.unlink(missing_ok=True)
if __name__=='__main__':main()
