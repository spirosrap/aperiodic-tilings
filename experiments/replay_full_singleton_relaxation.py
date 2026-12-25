"""Standalone direct-cell replay of the compact certificates from any
completed batches of the entire strict one-orbit relaxation. Reconstruct
frame tables from deterministic enumeration; no diagonal worklist is used
for rejections. An inconclusive record is rechecked by the exact worklist.
"""
import argparse, json, multiprocessing as mp, time, hashlib
from collections import Counter,defaultdict
from pathlib import Path
import audit_cyclic_independent as A
import fast_diagonal_exact as F
import full_singleton_relaxation as S

def check(test,msg):
    if not test:raise ValueError(msg)
def init(T):
    global templates
    templates=T

def replay(item):
    row,r=item;index,branch,base,slot,fr,h=row
    check((r['index'],r['branch'],r['base_index'],r['slot'],r['table_id'])==(index,branch,base,slot,h),'wrong indexed table')
    ch=A.children(fr,4)
    stage=r['stage'];P=None;d=None;first=None
    for d,P in A.language_levels(fr,4):
        if d<2:continue
        w=A.inversion_chain(4,ch,P)
        if w:
            first=('inversion-depth'+str(d)) if d<=3 else 'inversion-fixedpoint'
            break
    if stage.startswith('inversion'):
        check(stage==first and d==r['depth'],'inversion stage mismatch')
        chain=A.freeze(r['chain'])
        check(all(g==A.neg(A.eye(4)) for g,t in chain),'non-inversion rotation')
        check(A.verify_chain(4,ch,P,A.lift_chain(ch,4,chain)),'bad inversion chain')
    else:
        check(first is None and len(P)==r['P0_size'],'not an inversion survivor')
        if stage=='diagonal':
            chain=A.freeze(r['chain'])
            check(all(A.det(g)==1 and all(abs(x)==i+1 for i,x in enumerate(g)) for g,t in chain),'non-diagonal rotation')
            check(A.verify_chain(4,ch,P,A.lift_chain(ch,4,chain)),'bad diagonal chain')
        elif stage=='inconclusive':
            check(A.table_key({A.freeze(k):A.freeze(v) for k,v in r['frames']})==A.table_key(fr),'bad survivor frame')
            w,size=F.exact_diagonal(ch,P,templates)
            check(w is None and size==r['restricted_language_size'],'inconclusive result did not reproduce')
        else:raise ValueError('unknown stage')
    return index,branch,stage

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,default=S.WORK);ap.add_argument('--workers',type=int,default=6);args=ap.parse_args()
    start=time.perf_counter();rows,manifest=S.make_rows();recorded=json.loads((args.input/'manifest.json').read_text())
    check(all(recorded[k]==v for k,v in manifest.items()),'enumeration digest mismatch')
    bs=recorded['batch_size'];counts=Counter();seen=set();batches=sorted((args.input/'batches').glob('*.jsonl.gz'))
    check(len(batches)>0,'no completed batches')
    with mp.Pool(args.workers,initializer=init,initargs=(F.direct_templates(),)) as pool:
        for p in batches:
            i=int(p.name.split('.')[0]);lo=i*bs;hi=min(len(rows),lo+bs);records=S.read_batch(p)
            check(len(records)==hi-lo,'batch incomplete')
            for idx,b,stage in pool.imap_unordered(replay,zip(rows[lo:hi],records),chunksize=8):
                check(idx not in seen,'duplicate result');seen.add(idx);counts[b,stage]+=1
            if (i+1)%5==0:print('REPLAY batch',i,'tested',len(seen),'seconds',round(time.perf_counter()-start,2),flush=True)
    result=S.summary(counts,len(rows),time.perf_counter()-start)
    print('PASS',json.dumps(result,sort_keys=True),flush=True)
    if (args.input/'summary.json').exists():
        original=json.loads((args.input/'summary.json').read_text())
        for k in ['tested','stage_counts','branch_stage_counts']:check(result[k]==original[k],f'checkpoint {k} discrepancy')
if __name__=='__main__':main()
