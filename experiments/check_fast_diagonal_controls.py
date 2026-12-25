"""Compare candidate-driven closure with committed earlier exact 4D tests."""
from pathlib import Path
from collections import Counter
import multiprocessing as mp,time
import audit_cyclic_independent as A
import fast_diagonal_exact as F
R=Path(__file__).resolve().parents[1];E=R/'evidence'
def init(T):global templates;templates=T
def worker(r):
    tag,fr,want=r;ch=A.children(fr,4);P=A.full_language(fr,4)
    w,n=F.exact_diagonal(ch,P,templates)
    if bool(w)!=want:raise ValueError(('regression mismatch',tag,fr,want))
    if w:F.replay_compact(ch,P,w)
    return tag,'rejected' if w else 'inconclusive'
if __name__=='__main__':
    t0=time.perf_counter();rows=[]
    for branch,folder in [('identity','diagonal-study'),('halfturn','halfturn-study')]:
        positive={r['index'] for r in A.read_jsonl(E/folder/'short-certificates.jsonl') if r.get('stage','diagonal')=='diagonal'}
        for r in A.read_jsonl(E/folder/'z4-survivors.jsonl'):
            rows.append((branch,{A.freeze(k):A.freeze(v) for k,v in r['frames']},r['index'] in positive))
    for r in A.read_jsonl(E/'relaxed-pilot-closure'/'input-tables.jsonl'):
        rows.append(('strict-pilot',{A.freeze(k):A.freeze(v) for k,v in r['frames']},True))
    c=Counter()
    with mp.Pool(3,initializer=init,initargs=(F.direct_templates(),)) as p:
        for result in p.imap_unordered(worker,rows,chunksize=4):c[result]+=1
    if c!={('identity','rejected'):152,('identity','inconclusive'):48,('halfturn','rejected'):148,('halfturn','inconclusive'):48,('strict-pilot','rejected'):256}:raise ValueError(c)
    print('PASS exact reference outcomes (including 96 inconclusive controls)',dict(c),'seconds',round(time.perf_counter()-t0,3),flush=True)
