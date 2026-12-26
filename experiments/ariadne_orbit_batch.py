#!/usr/bin/env python3
"""Resumable bounded representative tests using a fixed pruned language.
Inputs explicit; solver answers checked by independent geometry/RUP replay or
exact finite witness check. Retain CNF manifest and compressed proof; regenerate CNF.
"""
import argparse,concurrent.futures,gzip,json,os,pathlib,subprocess,time
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--language',type=P,required=True);ap.add_argument('--out',type=P,required=True);ap.add_argument('--solver',required=True);ap.add_argument('--workers',type=int,default=1);ap.add_argument('--timeout',type=int,default=65);ap.add_argument('orbits',type=int,nargs='+');a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);lang=a.language.resolve();out=a.out.resolve()
 def run(i):
  d=out/f'orbit-{i:02d}';d.mkdir(exist_ok=True);receipt=d/'receipt.json'
  if receipt.exists():return json.loads(receipt.read_text())
  start=time.monotonic();common=['--orbit',str(i),'--language',str(lang)]
  subprocess.run(['python3','-B',str(ROOT/'experiments/ariadne_two_root_sat.py'),str(d),*common],check=True)
  with (d/'solver.log').open('w') as f:
   try:r=subprocess.run([a.solver,'--lrat','--no-binary',str(d/'two-root.cnf'),str(d/'two-root.lrat')],stdout=f,stderr=subprocess.STDOUT,timeout=a.timeout);rc=r.returncode
   except subprocess.TimeoutExpired:rc=124
  if rc==20:
   subprocess.run(['python3','-B',str(ROOT/'experiments/verify_ariadne_two_root.py'),str(d),str(d/'check.json'),*common],check=True)
   (d/'two-root.lrat.gz').write_bytes(gzip.compress((d/'two-root.lrat').read_bytes(),mtime=0));(d/'two-root.lrat').unlink();status='verified_unsat'
  elif rc==10:
   subprocess.run(['python3','-B',str(ROOT/'experiments/ariadne_two_root_sat.py'),str(d),'--model',str(d/'solver.log'),*common],check=True);status='finite_sat'
  else:status='inconclusive'
  res={'orbit':i,'status':status,'solver_exit':str(rc),'seconds':round(time.monotonic()-start,3)};receipt.write_text(json.dumps(res,indent=2)+'\n');print(res,flush=True)
  if status!='inconclusive':(d/'two-root.cnf').unlink()
  return res
 with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as ex:rr=list(ex.map(run,a.orbits))
 (out/'summary.json').write_text(json.dumps({'orbits':a.orbits,'results':rr},indent=2)+'\n');print('DONE',len(rr),flush=True)
if __name__=='__main__':main()
