#!/usr/bin/env python3
"""Run exact 8- then 32-parent-frame closure on the 256 saved strict defects.
Recompute P0 independently, cross-check upstream; replay each extracted proof
with the independent integer-cell verifier. No symmetry assumption on tables.
"""
from pathlib import Path
import argparse, hashlib, json, multiprocessing as mp, collections, time
import audit_cyclic_independent as A
import diagonal_closure_filter as D
import verify_diagonal_witnesses as V
from audit_singleton_relaxation import defects, HALF, SIGMA
ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidence'
INPUT=E/'independent-audit'/'singleton-pilot-survivors.jsonl'
OUT=E/'relaxed-pilot-closure'

def require(c,m):
    if not c: raise ValueError(m)

def read_tables():
    bases={}
    for b,folder in [('identity','diagonal-study'),('halfturn','halfturn-study')]:
        for r in A.read_jsonl(E/folder/'z4-survivors.jsonl'):
            bases[(b,r['index'])]={A.freeze(k):A.freeze(v) for k,v in r['frames']}
    rows=A.read_jsonl(INPUT); require(len(rows)==256,'unexpected pilot size')
    keys=set();ids=set()
    for r in rows:
        fr={A.freeze(k):A.freeze(v) for k,v in r['frames']};key=A.table_key(fr)
        require(key not in keys,'duplicate table');keys.add(key)
        b=r['branch'];i=r['base_index'];base=bases[b,i]
        require(any(A.table_key(q)==key for q in defects(base)),'not an exact defect of stored base')
        require(all(fr[A.move(HALF,v)]==A.conjugate(HALF,fr[v]) for v in A.S(4)),'half-turn condition')
        require(any(fr[A.move(SIGMA,v)]!=A.conjugate(SIGMA,fr[v]) for v in A.S(4)),'not strictly noncyclic')
        h=hashlib.sha256(json.dumps(key,separators=(',',':')).encode()).hexdigest()
        require(h not in ids,'duplicate hash');ids.add(h)
        r['table_id']=h
    return rows

def init(T,stage):
    global templates,stage_name
    templates=T;stage_name=stage
def encode(g):
    return tuple((i+1)*s for i,s in zip(*g))
def evaluate(row):
    fr={A.freeze(k):A.freeze(v) for k,v in row['frames']};ach=A.children(fr,4)
    P=A.full_language(fr,4)
    require(len(P)==row['P0_size'],'changed P0 size')
    require(A.inversion_chain(4,ach,P) is None,'not an inversion survivor')
    ch=D.Chair(4,fr);P0,_=D.language(ch,verbose=False)
    require(P==frozenset(A.unpose(p) for p in P0),'independent P0 disagreement')
    w=D.test(ch,P0,templates)
    out={'table_id':row['table_id'],'branch':row['branch'],'base_index':row['base_index'],
         'P0_size':len(P0),'stage':stage_name,'status':'inconclusive'}
    if w:
        chain=V.minimize(ch,P0,w)
        achain=tuple((encode(g),tuple(t),tuple(map(tuple,pairs))) for g,t,pairs in chain)
        require(A.verify_chain(4,ach,P,achain),'independent chain failure')
        out.update(status='rejected',proof=chain,proof_length=len(chain),offset=w['t'])
    return out

def run(rows,Gs,stage,workers):
    start=time.perf_counter()
    T=[x for g in Gs for x in D.gen(g)]
    print(stage,'proper parent frames',len(Gs),'geometric templates',len(T),flush=True)
    counts=collections.Counter();result={}
    with mp.Pool(workers,initializer=init,initargs=(T,stage)) as p:
        for r in p.imap_unordered(evaluate,rows,chunksize=1):
            require(r['table_id'] not in result,'duplicate outcome')
            result[r['table_id']]=r;counts[r['status']]+=1
            if len(result)%16==0:print(stage,len(result),dict(counts),round(time.perf_counter()-start,1),flush=True)
    require(set(result)=={r['table_id'] for r in rows},'missing outcome')
    ordered=[result[r['table_id']] for r in rows]
    (OUT/(stage+'.jsonl')).write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in ordered))
    print(stage,'FINAL',dict(counts),'seconds',round(time.perf_counter()-start,3),flush=True)
    return ordered

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--workers',type=int,default=6)
    args=ap.parse_args();OUT.mkdir(exist_ok=True,parents=True)
    rows=read_tables();print('input',len(rows),'sha256',hashlib.sha256(INPUT.read_bytes()).hexdigest(),flush=True)
    (OUT/'input-tables.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows))
    diag=[(tuple(range(4)),s) for s in D.product((1,-1),repeat=4) if D.det((tuple(range(4)),s))==1]
    cyclic=[(p,s) for p in [tuple((i+k)%4 for i in range(4)) for k in range(4)] for s in D.product((1,-1),repeat=4) if D.det((p,s))==1]
    require(len(diag)==8 and len(cyclic)==32,'rotation scope')
    d=run(rows,diag,'diagonal',args.workers)
    remain={r['table_id'] for r in d if r['status']=='inconclusive'}
    c=run([r for r in rows if r['table_id'] in remain],cyclic,'signed-cyclic',args.workers) if remain else []
    still={r['table_id'] for r in c if r['status']=='inconclusive'}
    if not remain:(OUT/'signed-cyclic.jsonl').write_text('')
    (OUT/'remaining-inconclusive.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows if r['table_id'] in still))
    counts=collections.Counter((r['branch'],r['stage'],r['status']) for r in d+c)
    print('BRANCH COUNTS',dict(counts),flush=True)
    print('COMPLETE',len(rows),'diagonal rejects',len(rows)-len(remain),'cyclic rejects',len(remain)-len(still),'inconclusive',len(still),flush=True)
if __name__=='__main__':main()
