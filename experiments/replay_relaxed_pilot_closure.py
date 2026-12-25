"""Independent replay of every saved pilot rejection, no upstream imports.
Verifies both diagonal and signed-cyclic parent-motion permissions. Diagonal
witnesses also reject under the signed-cyclic superset, with no need to run
a redundant saturation search on a table already contradicted.
"""
import audit_cyclic_independent as A
from audit_singleton_relaxation import HALF,SIGMA,defects
from pathlib import Path
from collections import Counter
from itertools import product
import json,hashlib,time
R=Path(__file__).resolve().parents[1]
F=R/'evidence'/'relaxed-pilot-closure'
def read(p):return A.read_jsonl(p)
def require(c,m):
    if not c:raise ValueError(m)
def enc(g):return tuple((i+1)*s for i,s in zip(*g))
def main():
    start=time.perf_counter()
    original=read(R/'evidence'/'independent-audit'/'singleton-pilot-survivors.jsonl')
    rows=read(F/'input-tables.jsonl')
    require([{k:v for k,v in r.items() if k!='table_id'} for r in rows]==original,'input tables changed')
    tables={r['table_id']:r for r in rows};require(len(tables)==len(rows)==256,'unique input identities')
    base={}
    for b,folder in [('identity','diagonal-study'),('halfturn','halfturn-study')]:
        for r in read(R/'evidence'/folder/'z4-survivors.jsonl'):
            base[(b,r['index'])]={A.freeze(k):A.freeze(v) for k,v in r['frames']}
    diagonal=read(F/'diagonal.jsonl');cyclic=read(F/'signed-cyclic.jsonl')
    require(len(diagonal)==256 and {r['table_id'] for r in diagonal}==tables.keys(),'bad coverage')
    dset={enc((tuple(range(4)),s)) for s in product((1,-1),repeat=4) if s.count(-1)%2==0}
    cset={enc((p,s)) for p in [tuple((i+k)%4 for i in range(4)) for k in range(4)] for s in product((1,-1),repeat=4) if A.det(enc((p,s)))==1}
    require(len(dset)==8 and len(cset)==32 and dset<=cset,'bad rotation groups')
    require(not cyclic and not read(F/'remaining-inconclusive.jsonl'),'unexpected residue')
    counts=Counter();lengths=Counter();finals=Counter()
    for r in diagonal:
        require(r['status']=='rejected' and r['stage']=='diagonal','expected diagonal witness')
        table=tables[r['table_id']]; fr={A.freeze(k):A.freeze(v) for k,v in table['frames']}
        key=A.table_key(fr)
        require(hashlib.sha256(json.dumps(key,separators=(',',':')).encode()).hexdigest()==r['table_id'],'wrong table hash')
        require(r['branch']==table['branch'] and r['base_index']==table['base_index'],'bad source identity')
        require(any(A.table_key(q)==key for q in defects(base[r['branch'],r['base_index']])),'bad defect provenance')
        require(all(fr[A.move(HALF,v)]==A.conjugate(HALF,fr[v]) for v in A.S(4)),'bad half-turn equivariance')
        require(any(fr[A.move(SIGMA,v)]!=A.conjugate(SIGMA,fr[v]) for v in A.S(4)),'incorrect cyclic equivariance')
        ch=A.children(fr,4);P=A.full_language(fr,4)
        require(len(P)==r['P0_size']==table['P0_size'],'bad P0 count')
        require(A.inversion_chain(4,ch,P) is None,'not an inversion survivor')
        chain=tuple((enc(g),tuple(t),tuple(map(tuple,pairs))) for g,t,pairs in r['proof'])
        require(all(g in dset for g,t,pairs in chain),'proof uses non-diagonal orientation')
        require(all(g in cset for g,t,pairs in chain),'proof uses non-signed-cyclic orientation')
        require(len(chain)==r['proof_length'] and tuple(r['offset'])==chain[-1][1],'bad proof metadata')
        require(A.verify_chain(4,ch,P,chain),'bad proof')
        counts[table['branch']]+=1;lengths[len(chain)]+=1;finals[chain[-1][0]]+=1
    require(counts=={'identity':128,'halfturn':128},'branch counts differ')
    print('PASS exact independent replay',dict(counts),'total',sum(counts.values()),flush=True)
    print('PASS all 256 proofs also lie in signed-cyclic superset; no additional saturation necessary',flush=True)
    print('proof length distribution',dict(sorted(lengths.items())),'final parent frames',dict(finals),'seconds',round(time.perf_counter()-start,3),flush=True)
if __name__=='__main__':main()
