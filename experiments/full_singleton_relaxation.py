"""Exact resumable scan of all 152,064 strict one-singleton-orbit defects.
No external geometry imports; canonical IDs, batch checkpoints, compact
replayable odd-offset chains and exact per-stage counts. No extrapolation.
"""
import argparse, gzip, hashlib, itertools, json, multiprocessing as mp, os, time
from collections import Counter,defaultdict
from pathlib import Path
import audit_cyclic_independent as A
import fast_diagonal_exact as F
from audit_singleton_relaxation import defects
ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT/'.work'/'full-singleton-relaxation'
N=152064
def need(test,msg):
    if not test:raise ValueError(msg)
def hash_key(key):
    return hashlib.sha256(json.dumps(key,separators=(',',':')).encode()).hexdigest()
def make_rows():
    """Base order interleaves the two outer-zero branches for each orbit choice."""
    group=[tuple((i+k)%4 for i in range(4)) for k in range(4)]
    data=A.equivariant_choices(group)
    need([(len(orb),len(opts)) for _,orb,opts in data]==[(1,2),(4,12),(4,12),(2,4),(4,12)],'base orbit counts')
    counts=Counter();digest=hashlib.sha256();keys=set();rows=[]
    for index,other in enumerate(itertools.product(*(d[2] for d in data[1:]))):
        for zero in data[0][2]:
            base=A.build_table(group,data,(zero,*other));branch='identity' if zero==(0,1,2,3) else 'halfturn'
            for slot,fr in enumerate(defects(base)):
                key=A.table_key(fr);need(key not in keys,'duplicate relaxed table');keys.add(key)
                h=hash_key(key);counts[branch]+=1;digest.update((h+'\n').encode())
                rows.append((len(rows),branch,index,slot,fr,h))
    need(len(rows)==N and counts=={'identity':76032,'halfturn':76032},'enumeration incomplete')
    return rows,{'total':len(rows),'branch_counts':dict(counts),'ordered_table_id_sha256':digest.hexdigest()}
def init(T):global templates;templates=T
def evaluate(row):
    index,branch,base,slot,fr,h=row;ch=A.children(fr,4)
    P=None
    for d,P in A.language_levels(fr,4):
        if d<2:continue
        w=A.inversion_chain(4,ch,P)
        if w:
            stage='inversion-depth'+str(d) if d<=3 else 'inversion-fixedpoint'
            F.replay_compact(ch,P,w)
            return {'index':index,'branch':branch,'base_index':base,'slot':slot,'table_id':h,'stage':stage,'depth':d,'chain':w}
    w,size=F.exact_diagonal(ch,P,templates)
    if w is not None:return {'index':index,'branch':branch,'base_index':base,'slot':slot,'table_id':h,'stage':'diagonal','P0_size':len(P),'chain':w}
    return {'index':index,'branch':branch,'base_index':base,'slot':slot,'table_id':h,'stage':'inconclusive','P0_size':len(P),'restricted_language_size':size,'frames':list(fr.items())}
def atomic_json(path,obj):
    tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n');tmp.replace(path)
def read_batch(p):
    with gzip.open(p,'rt') as f:return [json.loads(x) for x in f]
def write_batch(path,records):
    tmp=path.with_suffix(path.suffix+'.tmp')
    with tmp.open('wb') as raw:
        with gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as f:
            for r in records:f.write((json.dumps(r,sort_keys=True,separators=(',',':'))+'\n').encode())
    tmp.replace(path)
def code_hashes():
    return {name:hashlib.sha256((ROOT/'experiments'/name).read_bytes()).hexdigest() for name in ['audit_cyclic_independent.py','audit_singleton_relaxation.py','fast_diagonal_exact.py','full_singleton_relaxation.py']}
def summary(counts,rows_total,elapsed):
    agg=Counter()
    for (b,stage),n in counts.items():agg[stage]+=n
    return {'enumerated':rows_total,'tested':sum(agg.values()),'stage_counts':dict(agg),'branch_stage_counts':{b:{s:n for (bb,s),n in counts.items() if bb==b} for b in ('identity','halfturn')},'remaining_unprocessed':rows_total-sum(agg.values()),'status':'complete' if sum(agg.values())==rows_total else 'bounded-checkpoint','elapsed_this_run_sec':round(elapsed,3)}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=WORK);ap.add_argument('--workers',type=int,default=6);ap.add_argument('--batch-size',type=int,default=2048);ap.add_argument('--max-new-batches',type=int,default=0);ap.add_argument('--time-budget',type=float,default=0,help='Stop at complete batch after seconds (0 unlimited)');args=ap.parse_args()
    out=args.output;out.mkdir(parents=True,exist_ok=True);(out/'batches').mkdir(exist_ok=True)
    start=time.perf_counter();print('Enumerating and checking every frame table...',flush=True)
    rows,manifest=make_rows();manifest.update(batch_size=args.batch_size,code_sha256=code_hashes())
    # Exact regression: all 4,356 original pilot table IDs occur in the full family.
    pilot=A.read_jsonl(ROOT/'evidence'/'relaxed-pilot-closure'/'input-tables.jsonl')
    pilot_ids={r['table_id'] for r in pilot}
    need(len(pilot_ids)==256 and pilot_ids<={r[-1] for r in rows},'hard pilot IDs missing')
    manifest['all_256_prior_hard_pilot_ids_included']=True
    old=out/'manifest.json'
    if old.exists():need(json.loads(old.read_text())==manifest,'resume manifest mismatch')
    else:atomic_json(old,manifest)
    print('ENUMERATION',json.dumps(manifest,sort_keys=True),'seconds',round(time.perf_counter()-start,2),flush=True)
    counts=Counter();n_batches=0
    completed=set()
    for q in sorted((out/'batches').glob('*.jsonl.gz')):
        b=int(q.name.split('.')[0]);lo=b*args.batch_size;hi=min(N,lo+args.batch_size)
        recs=read_batch(q);need(len(recs)==hi-lo,'incomplete committed batch')
        for row,r in zip(rows[lo:hi],recs):
            need(r['index']==row[0] and r['table_id']==row[-1],'checkpoint identity mismatch')
            counts[r['branch'],r['stage']]+=1
        completed.add(b)
    templates=F.direct_templates()
    print('RESUME',sum(counts.values()),'templates',len(templates),flush=True)
    with mp.Pool(args.workers,initializer=init,initargs=(templates,)) as pool:
        for b,lo in enumerate(range(0,N,args.batch_size)):
            if b in completed:continue
            hi=min(N,lo+args.batch_size)
            recs=list(pool.imap_unordered(evaluate,rows[lo:hi],chunksize=8));recs.sort(key=lambda r:r['index'])
            need(len(recs)==hi-lo and all(r['index']==lo+i for i,r in enumerate(recs)),'batch coverage')
            for r in recs:counts[r['branch'],r['stage']]+=1
            write_batch(out/'batches'/f'{b:04d}.jsonl.gz',recs);n_batches+=1
            stat=summary(counts,N,time.perf_counter()-start);atomic_json(out/'summary.json',stat)
            print('CHECKPOINT',b,json.dumps(stat,sort_keys=True),flush=True)
            if args.max_new_batches and n_batches>=args.max_new_batches:break
            if args.time_budget and time.perf_counter()-start>=args.time_budget:break
    stat=summary(counts,N,time.perf_counter()-start);atomic_json(out/'summary.json',stat)
    print('FINAL',json.dumps(stat,sort_keys=True),flush=True)
    with (out/'inconclusive.jsonl').open('w') as f:
        for file in sorted((out/'batches').glob('*.jsonl.gz')):
            for r in read_batch(file):
                if r['stage']=='inconclusive':f.write(json.dumps(r,sort_keys=True)+'\n')
if __name__=='__main__':main()
