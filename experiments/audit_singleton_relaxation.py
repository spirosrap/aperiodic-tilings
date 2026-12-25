"""Exact pilot of a one-orbit symmetry defect around all 396 cyclic hard cases.
Independent signed-axis/cell-geometry checker; no earlier filter imports.
"""
from audit_cyclic_independent import *
import argparse
from pathlib import Path

def singleton(i):return tuple(int(j==i) for j in range(4))
SIGMA=(1,2,3,0); HALF=(2,3,0,1)
ODD=[p for p in permutations(range(4)) if parity(p)==-1]
def defects(fr):
    # Keep the sigma^2 orbit {e3,e1} fixed; change {e0,e2}. All other
    # outer orbit frames and translated center remain precisely as before.
    for p in ODD:
        if p==fr[singleton(0)]:continue
        f=dict(fr);f[singleton(0)]=p;f[singleton(2)]=conjugate(HALF,p)
        check(all(parity(f[v])==(-1)**sum(v) for v in S(4)),'invalid parity')
        check(all(f[move(HALF,v)]==conjugate(HALF,f[v]) for v in S(4)),'half-turn equivariance failed')
        check(any(f[move(SIGMA,v)]!=conjugate(SIGMA,f[v]) for v in S(4)),'not a strict symmetry defect')
        yield f
def evaluate(item):
    branch,index,fr=item;ch=children(fr,4)
    for d,P in language_levels(fr,4):
        if d>=2:
            w=inversion_chain(4,ch,P)
            if w:
                verify_chain(4,ch,P,lift_chain(ch,4,w))
                return (branch,index,str(d) if d<=3 else 'fixedpoint',None)
    return (branch,index,'inconclusive',{'frames':[[k,p] for k,p in fr.items()],'P0_size':len(P)})
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--workers',type=int,default=6);args=ap.parse_args()
    t0=time.perf_counter();rows=[]
    for branch,folder in [('identity','diagonal-study'),('halfturn','halfturn-study')]:
        for row in read_jsonl(E/folder/'z4-survivors.jsonl'):
            fr={freeze(k):freeze(p) for k,p in row['frames']}
            rows.extend((branch,row['index'],f) for f in defects(fr))
    check(len(rows)==396*11==4356,'bad size')
    check(len({table_key(fr) for _,_,fr in rows})==len(rows),'duplicate candidates')
    counts=defaultdict(Counter);surv=[]
    with mp.Pool(args.workers) as pool:
        for b,i,stage,r in pool.imap_unordered(evaluate,rows,chunksize=8):
            counts[b][stage]+=1
            if r:surv.append({'branch':b,'base_index':i,**r})
    print('PILOT exact counts',dict((b,dict(c)) for b,c in counts.items()),'total',len(rows),'inconclusive',len(surv),'seconds',round(time.perf_counter()-t0,3),flush=True)
    out=E/'independent-audit'/'singleton-pilot-survivors.jsonl'
    out.write_text(''.join(json.dumps(s,sort_keys=True)+'\n' for s in sorted(surv,key=lambda r:(r['branch'],r['base_index'],str(r['frames'])))))
if __name__=='__main__':main()
