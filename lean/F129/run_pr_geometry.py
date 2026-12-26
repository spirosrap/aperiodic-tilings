"""Resumable Lean-only verification of Pr geometry rows."""
import argparse, concurrent.futures, hashlib, json, os, pathlib, re, subprocess, time
P=pathlib.Path
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic(path,obj):
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(obj,indent=2)+'\n');tmp.replace(path)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--lean',required=True)
    ap.add_argument('--stage',choices=['modules'],required=True)
    ap.add_argument('--workers',type=int,default=1,choices=[1,2])
    ap.add_argument('--timeout',type=int,default=180)
    ap.add_argument('--start',type=int,default=0)
    ap.add_argument('--end',type=int)
    args=ap.parse_args()
    base=P.cwd()
    out=base/'pr-rows'
    manifest=json.loads((out/'manifest.json').read_text())
    names=manifest[args.stage] if args.stage!='aggregate' else [manifest['aggregate']]
    end=len(names) if args.end is None else args.end
    assert 0<=args.start<end<=len(names)
    names=names[args.start:end]
    lock=out/f'{args.stage}-{args.start}-{end}.lock'
    fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    os.write(fd,str(os.getpid()).encode());os.close(fd)
    try:
        inputs={n:sha(base/n) for n in ('GeometryBase.olean','Concrete.olean','Reflection.olean','Affine.olean','ParentSeed.olean','FrameGroup.olean','Normalization.olean','ActualCover.olean','RootCert.olean','Roles.olean','RoleNormalization.olean','ResolutionBase.olean','CNFBridge.olean','UBridge.olean','UGeometryRows.olean','PrBridge.olean')}
        def run(name):
            src=out/(name+'.lean');receipt=out/(name+'.json');ole=out/(name+'.olean');log=out/(name+'.log')
            deps={n:sha(base/('upr-geometry' if n.startswith('GC') else 'sparse-cases' if n.startswith('Sparse') else 'u-rows')/(n+'.olean')) for n in re.findall(r'^import (GC\d+|UH\d+|UC\d+|Sparse_Pr_\d+)$',src.read_text(),re.M)}
            source_sha=sha(src)
            if receipt.exists() and ole.exists():
                r=json.loads(receipt.read_text())
                if r.get('status')=='pass' and r.get('inputs')==inputs and r.get('deps')==deps and r.get('source_sha')==source_sha and r.get('olean_sha')==sha(ole): return r
            t=time.monotonic(); env=dict(os.environ,LEAN_PATH=str(base)+':'+str(out)+':'+str(base/'upr-geometry')+':'+str(base/'u-rows')+':'+str(base/'sparse-cases'))
            try:
                q=subprocess.run([args.lean,'-j','1','-o',str(ole),str(src)],cwd=base,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=args.timeout,text=True)
                details=q.stdout;rc=q.returncode
                matches=re.findall(r'depends on axioms: \[([^\]]*)\]',details)
                standard={'propext','Classical.choice','Quot.sound'}
                allowed=all(set(s.split(', '))<=standard for s in matches)
                expected=1
                ok=rc==0 and ole.exists() and len(matches)==expected and allowed and 'sorryAx' not in details
                status='pass' if ok else 'failed'
            except subprocess.TimeoutExpired as e:
                details=e.stdout or ''
                if isinstance(details,bytes):details=details.decode(errors='replace')
                details+='\nTIMEOUT\n';status='timeout';rc=124
            log.write_text(details)
            result={'name':name,'status':status,'seconds':round(time.monotonic()-t,2),'returncode':rc,'inputs':inputs,'deps':deps,'source_sha':source_sha,'olean_sha':sha(ole) if status=='pass' else None}
            atomic(receipt,result)
            return result
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            fs=[pool.submit(run,n) for n in names]
            for f in concurrent.futures.as_completed(fs):
                r=f.result();print(r['name'],r['status'],r['seconds'],flush=True)
        rr=[json.loads((out/(n+'.json')).read_text()) for n in names]
        summary={'stage':args.stage,'range':[args.start,end],'total':len(names),'pass':sum(x['status']=='pass' for x in rr),'failed':[x['name'] for x in rr if x['status']=='failed'],'timeout':[x['name'] for x in rr if x['status']=='timeout']}
        atomic(out/f'{args.stage}-{args.start}-{end}-summary.json',summary);print(summary,flush=True)
    finally: lock.unlink(missing_ok=True)
if __name__=='__main__':main()
