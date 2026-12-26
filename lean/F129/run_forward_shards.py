#!/usr/bin/env python3
"""Bounded, resumable kernel replay of all 129 F129 forward interfaces.
Run on ThinkBook next to the successfully compiled ForwardPilot.lean dependencies.
One proof per interface, no native_decide, no new frame-table search.
"""
import argparse, concurrent.futures, hashlib, json, os, pathlib, subprocess, time
P=pathlib.Path
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write_json(path,obj):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(obj,indent=2)+'\n');tmp.replace(path)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--lean',required=True)
    p.add_argument('--workers',type=int,default=2,choices=[1,2])
    p.add_argument('--timeout',type=int,default=180)
    p.add_argument('--start',type=int,default=0)
    p.add_argument('--end',type=int,default=129)
    p.add_argument('--out',default='forward-shards')
    a=p.parse_args()
    if not 0 <= a.start < a.end <= 129: p.error('invalid unique index range')
    base=P.cwd()
    out=base/a.out
    out.mkdir(exist_ok=True)
    lock=out/'active.lock'
    try:
        fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
        os.write(fd,str(os.getpid()).encode());os.close(fd)
    except FileExistsError:
        raise SystemExit('Another or interrupted driver exists: inspect active.lock before restarting.')
    try:
        inputs={str(f):sha(base/f) for f in ('GeometryBase.lean','Concrete.lean','ForwardPilot.lean','GeometryBase.olean','Concrete.olean','ForwardPilot.olean')}
        write_json(out/'inputs.json',inputs)
        def run(i):
            name=f'Fwd{i:03d}'
            source=out/(name+'.lean'); receipt=out/(name+'.json'); log=out/(name+'.log'); ole=out/(name+'.olean')
            content=f'''import ForwardPilot
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry
theorem fwd_{i:03d} : forwardCheck pstar[{i}]! = true := by decide +kernel
#print axioms fwd_{i:03d}
end F129.Geometry
'''
            source.write_text(content)
            source_sha=sha(source)
            if receipt.exists() and ole.exists():
                r=json.loads(receipt.read_text())
                if r.get('status')=='pass' and r.get('inputs')==inputs and r.get('source_sha')==source_sha and r.get('olean_sha')==sha(ole):
                    return r
            t=time.monotonic()
            env=dict(os.environ,LEAN_PATH=str(base)+':'+str(out))
            try:
                q=subprocess.run([a.lean,'-j','1','-o',str(ole),str(source)],cwd=base,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=a.timeout,text=True)
                details=q.stdout
                ok=q.returncode==0 and ole.exists() and 'sorryAx' not in details and f"'F129.Geometry.fwd_{i:03d}' depends on axioms:" in details
                status='pass' if ok else 'failed'
                rc=q.returncode
            except subprocess.TimeoutExpired as e:
                details=(e.stdout or b'')
                if isinstance(details,bytes): details=details.decode(errors='replace')
                details+='\nTIMEOUT\n'; status='timeout';rc=124
            log.write_text(details)
            r={'index':i,'status':status,'seconds':round(time.monotonic()-t,2),'returncode':rc,'source_sha':source_sha,'inputs':inputs,'olean_sha':sha(ole) if status=='pass' else None}
            write_json(receipt,r)
            return r
        with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
            fs=[pool.submit(run,i) for i in range(a.start,a.end)]
            for f in concurrent.futures.as_completed(fs):
                r=f.result()
                print(r['index'],r['status'],r['seconds'],flush=True)
        rr=[json.loads((out/f'Fwd{i:03d}.json').read_text()) for i in range(a.start,a.end)]
        summary={'range':[a.start,a.end], 'total':a.end-a.start, 'pass':sum(r['status']=='pass' for r in rr), 'failed':[r['index'] for r in rr if r['status']=='failed'], 'timeout':[r['index'] for r in rr if r['status']=='timeout']}
        write_json(out/'summary.json',summary)
        print(summary,flush=True)
    finally:
        lock.unlink(missing_ok=True)
if __name__=='__main__': main()
