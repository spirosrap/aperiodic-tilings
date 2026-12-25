"""Bounded pilot only: two fixed cyclic base indices, both zero branches,
all 12 x 12 independent opposite singleton choices. No full-family mode."""
import hashlib, itertools, json, time
from collections import Counter, defaultdict
from pathlib import Path
import audit_cyclic_independent as A
import fast_diagonal_exact as F
from audit_singleton_relaxation import singleton, ODD, SIGMA, HALF, defects
from full_singleton_relaxation import hash_key, read_batch

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence'/'independent-singletons'
OLD=ROOT/'evidence'/'full-singleton-relaxation'
ANCHORS=(0,6109)
GROUP=[tuple((i+k)%4 for i in range(4)) for k in range(4)]
DATA=A.equivariant_choices(GROUP)
RAW=2*12*12*4*12*12**2
def require(c,m):
    if not c: raise ValueError(m)
def dump(name,obj):
    (OUT/name).write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
def jsonl(name,rows):
    (OUT/name).write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows))
def base_table(index,branch):
    other=next(itertools.islice(itertools.product(*(d[2] for d in DATA[1:])),index,None))
    return A.build_table(GROUP,DATA,(DATA[0][2][branch],*other))
def reconstruct(fr):
    # Recover the unique cyclic base from e3, retained e1, and unchanged orbits.
    base=dict(fr)
    for g in GROUP:
        w=A.move(g,singleton(3))
        base[w]=A.conjugate(g,fr[singleton(3)])
    require(all(base[A.move(SIGMA,v)]==A.conjugate(SIGMA,base[v]) for v in A.S(4)),
            'not a valid cyclic base')
    require(all(fr[v]==base[v] for v in A.S(4) if v not in (singleton(0),singleton(2))), 'retained frames')
    require(fr['0']==A.zeros(0)+tuple(range(4)), 'fixed center')
    require(all(A.parity(fr[v])==(-1)**sum(v) for v in A.S(4)), 'parity')
    return base
def rows():
    require([(len(orb),len(opts)) for _,orb,opts in DATA]==[(1,2),(4,12),(4,12),(2,4),(4,12)],'orbit domain sizes')
    require(len(ODD)==12 and RAW==1990656,'raw count')
    seen=set(); result=[]
    for index in ANCHORS:
        for b in range(2):
            base=base_table(index,b)
            old={A.table_key(fr):s for s,fr in enumerate(defects(base))}
            require(len(old)==11,'old family count')
            for i,x in enumerate(ODD):
                for j,y in enumerate(ODD):
                    fr=dict(base);fr[singleton(0)]=x;fr[singleton(2)]=y
                    key=A.table_key(fr)
                    require(key not in seen and A.table_key(reconstruct(fr))==A.table_key(base),'duplicate or reconstruction')
                    seen.add(key)
                    half=y==A.conjugate(HALF,x)
                    membership='cyclic_control' if key==A.table_key(base) else 'strict_control' if key in old else 'new_off_halfturn'
                    require(half==(membership!='new_off_halfturn'),'membership mismatch')
                    slot=old.get(key)
                    result.append({'base_index':index,'branch':['identity','halfturn'][b],
                     'choice_indices':[i,j],'table_id':hash_key(key),'membership':membership,
                     'old_index':None if slot is None else (2*index+b)*11+slot,'frames':list(fr.items())})
    require(len(result)==576 and Counter(r['membership'] for r in result)=={'cyclic_control':4,'strict_control':44,'new_off_halfturn':528},'pilot coverage')
    return result
def old_record(index,cache):
    bs=2048;bid=index//bs
    if bid not in cache:cache[bid]=read_batch(OLD/'batches'/f'{bid:04d}.jsonl.gz')
    return cache[bid][index%bs]
def signed_cyclic_templates():
    # Independent exact geometry by halo differences; includes diagonal.
    owner=A.base_geometry(4);halo=defaultdict(set)
    for a,i in owner.items():
        for d in A.directions(4):
            h=A.add(a,d)
            if h not in owner:halo[h].add(i)
    result={}
    for p in GROUP:
        for signs in itertools.product((1,-1),repeat=4):
            g=tuple((i+1)*s for i,s in zip(p,signs))
            if A.det(g)!=1:continue
            b={A.cell_transform(g,(0,)*4,c):j for c,j in owner.items()}
            overlap={A.sub(x,y) for x in owner for y in b};contact=defaultdict(set)
            for h,ii in halo.items():
                for y,j in b.items():
                    t=A.sub(h,y)
                    if t not in overlap:contact[t].update((i,j) for i in ii)
            for t,pairs in contact.items():result[g,t]=tuple(sorted(pairs))
    require(len(result)==86652,'signed cyclic templates')
    return result
def main():
    OUT.mkdir(exist_ok=True,parents=True);start=time.perf_counter()
    rr=rows();jsonl('tables.jsonl',rr)
    dump('manifest.json',{'raw_family_size':RAW,'anchors':list(ANCHORS),'branches':['identity','halfturn'],
        'design':'All 144 ordered (e0,e2) odd-permutation pairs for each of four fixed bases; no further scan.',
        'pilot_size':len(rr),'membership_counts':dict(Counter(r['membership'] for r in rr)),
        'tables_sha256':hashlib.sha256((OUT/'tables.jsonl').read_bytes()).hexdigest(),
        'code_sha256':{n:hashlib.sha256((ROOT/'experiments'/n).read_bytes()).hexdigest() for n in ['independent_singletons_pilot.py','audit_cyclic_independent.py','fast_diagonal_exact.py']}})
    print('DECLARED pilot',len(rr),'raw',RAW,flush=True)
    diag=F.direct_templates();cyclic=None;cache={};out=[]
    for r in rr:
        fr={A.freeze(v):A.freeze(p) for v,p in r['frames']};ch=A.children(fr,4)
        require(A.geometry(ch,4)==A.base_geometry(4),'actual partition')
        first=None;P=None;depth=None
        for depth,P in A.language_levels(fr,4):
            if depth<2:continue
            w=A.inversion_chain(4,ch,P)
            if w:
                first='inversion-depth'+str(depth) if depth<=3 else 'inversion-fixedpoint'
                break
        if first is None:
            w,size=F.exact_diagonal(ch,P,diag)
            if w is not None:first='diagonal'
            else:
                if cyclic is None:cyclic=signed_cyclic_templates()
                w,size=F.exact_diagonal(ch,P,cyclic)
                first='signed-cyclic' if w is not None else 'inconclusive'
        record={k:v for k,v in r.items() if k!='frames'}
        record.update(stage=first,depth=depth,initial_language_size=len(P))
        if w is not None:
            # Finder-independent compact proof replay using direct-cell geometry.
            require(A.verify_chain(4,ch,P,A.lift_chain(ch,4,w)),'proof replay')
            record['chain']=w
            record['terminal_parent']=w[-1]
        else:record['restricted_language_size']=size
        if r['old_index'] is not None:
            old=old_record(r['old_index'],cache)
            require(old['table_id']==r['table_id'] and old['stage']==first,'old control disagreement')
            record['old_stage']=old['stage']
        out.append(record)
        if len(out)%144==0:print('CHECKPOINT',len(out),dict(Counter(x['stage'] for x in out)),flush=True)
    jsonl('results.jsonl',out);jsonl('inconclusive.jsonl',[x for x in out if x['stage']=='inconclusive'])
    counts=Counter((r['membership'],r['branch'],r['stage']) for r in out)
    summary={'tested':len(out),'raw_family_size':RAW,'unprocessed':RAW-len(out),'stage_counts':dict(Counter(r['stage'] for r in out)),
       'by_membership_and_branch':[{'membership':m,'branch':b,'stage':s,'count':n} for (m,b,s),n in sorted(counts.items())],
       'by_base_branch':[{'base_index':i,'branch':b,'counts':dict(Counter(r['stage'] for r in out if r['base_index']==i and r['branch']==b))} for i in ANCHORS for b in ('identity','halfturn')],
       'strict_controls_match':44,'elapsed_seconds':round(time.perf_counter()-start,3)}
    dump('summary.json',summary);print('FINAL',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
