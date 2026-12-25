"""Bounded guarded Horn proof, not a coarsening search over tables.
Fixed 8 strata x 48 parameter points, 19 saved even parent configurations."""
import hashlib,itertools,json,time
from collections import defaultdict,Counter
from pathlib import Path
import audit_cyclic_independent as A
import independent_singletons_pilot as B
from audit_singleton_relaxation import singleton,ODD
from full_singleton_relaxation import hash_key

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence'/'four-contact-guard-fiber'
E=ROOT/'evidence'
FIXED_E3=(0,1,3,2); FIXED_ADJ=(0,3,1,2)
STRATA=list(itertools.product(range(2),(5,10),(1,6)))
DOMAIN=list(itertools.product(B.DATA[3][2],B.DATA[4][2]))
ALL=(1<<48)-1
def need(c,m):
    if not c:raise ValueError(m)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,obj):p.write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
def mask(n):return f'{n:012x}'
def map_rows(m):return [[q,mask(v)] for q,v in sorted(m.items()) if v]
def table(b,i,j,a,t):
    fr=A.build_table(B.GROUP,B.DATA,(B.DATA[0][2][b],FIXED_E3,FIXED_ADJ,a,t))
    fr[singleton(0)]=ODD[i];fr[singleton(2)]=ODD[j]
    return fr
def prepare():
    OUT.mkdir(exist_ok=True,parents=True)
    source=E/'four-hard-bases'/'results.jsonl'
    prior=[r for r in A.read_jsonl(source) if r['stage']=='diagonal']
    pool=sorted({A.freeze(p) for r in prior for p in r['chain'] if all(v%2==0 for v in p[1])})
    need(len(prior)==32 and len(pool)==19 and len(DOMAIN)==48,'bounded design')
    manifest={'fixed_e3':FIXED_E3,'fixed_adjacent_weight2':FIXED_ADJ,'strata':STRATA,'domain':DOMAIN,
        'size':384,'seed_level':3,'even_parent_pool':pool,'pool_source_sha256':sha(source),
        'pool_source':'evidence/four-hard-bases/results.jsonl','branch_axis_rule':{'1':[1,0,0,0],'6':[0,1,0,0]},
        'proof_rule':'synchronous guarded Horn implications, no other parent poses or full closure'}
    dump(OUT/'manifest.json',manifest)
    print('PREDECLARED 8 x 48 finite guards; 19 saved even templates',flush=True)
def main():
    start=time.perf_counter();manifest=json.loads((OUT/'manifest.json').read_text());pool=A.freeze(manifest['even_parent_pool'])
    need(sha(E/'four-hard-bases'/'results.jsonl')==manifest['pool_source_sha256'],'source digest')
    need(len(pool)==19 and A.freeze(manifest['strata'])==tuple(STRATA) and A.freeze(manifest['domain'])==tuple(DOMAIN),'design changed')
    results=[];ids=set();member=Counter();previous=set()
    for folder in ('independent-singletons','four-hard-bases'):
        previous.update(r['table_id'] for r in A.read_jsonl(E/folder/'tables.jsonl'))
    new=0;overlap=0
    for b,i,j in STRATA:
        seed=defaultdict(int);variants={p:defaultdict(int) for p in pool};termvar=defaultdict(int);tables=[]
        terminal=((-1,-2,3,4),(1,0,0,0) if j==1 else (0,1,0,0))
        for k,(a,t) in enumerate(DOMAIN):
            fr=table(b,i,j,a,t);ch=A.children(fr,4);need(A.geometry(ch,4)==A.base_geometry(4),'partition')
            h=hash_key(A.table_key(fr));need(h not in ids,'duplicate');ids.add(h)
            half=fr[singleton(2)]==A.conjugate(B.HALF,fr[singleton(0)])
            cyclic=B.reconstruct(fr)==fr
            m='cyclic' if cyclic else 'strict' if half else 'off_halfturn'
            member[m]+=1
            if m=='off_halfturn':
                if h in previous:overlap+=1
                else:new+=1
            tables.append({'k':k,'id':h,'membership':m,'previous_pilot':h in previous})
            levels=dict(itertools.islice(A.language_levels(fr,4),3));L=levels[3]
            for q in L:seed[q]|=1<<k
            for p in pool:
                R=A.requirements(4,ch,*p);need(R is not None,'invalid template')
                variants[p][tuple(sorted(R))]|=1<<k
            R=A.requirements(4,ch,*terminal);need(R is not None,'invalid odd parent')
            termvar[tuple(sorted(R))]|=1<<k
        # The masks give exact finite guards; conjunction is bitwise AND.
        support=dict(seed);rounds=[]
        for _ in range(20):
            out=dict(support);fires=[]
            for idx,p in enumerate(pool):
                q=(p[0],tuple(v//2 for v in p[1]))
                admit=0
                for R,guard in variants[p].items():
                    m=guard
                    for z in R:m&=support.get(z,0)
                    admit|=m
                gain=admit & ~support.get(q,0)
                if gain:fires.append([idx,mask(gain)])
                if admit:
                    out[q]=out.get(q,0)|admit;iv=A.revert(q);out[iv]=out.get(iv,0)|admit
            if out==support:break
            rounds.append(fires);support=out
        else:raise ValueError('unexpected round limit')
        covered=0
        for R,guard in termvar.items():
            m=guard
            for q in R:m&=support.get(q,0)
            covered|=m
        # Compare deliberately stronger unguarded intersection method.
        common={q for q,m in seed.items() if m==ALL};initial_common=len(common);added=0
        while True:
            n=len(common)
            for p in pool:
                R=set.union(*(set(r) for r in variants[p]))
                if R<=common:
                    q=(p[0],tuple(v//2 for v in p[1]));common.update((q,A.revert(q)))
            if len(common)==n:break
            added+=len(common)-n
        results.append({'stratum':[b,i,j],'tables':tables,'seed_guards':map_rows(seed),
            'rules':[{'parent':p,'variants':[[R,mask(g)] for R,g in sorted(variants[p].items())]} for p in pool],
            'rounds':rounds,'terminal':terminal,'terminal_variants':[[R,mask(g)] for R,g in sorted(termvar.items())],
            'terminal_covered':mask(covered),'terminal_covered_count':covered.bit_count(),'unguarded_common_seed_size':initial_common,
            'unguarded_added':added,'uniform_all':covered==ALL})
        print('STRATUM',b,i,j,'seed union',len(seed),'rounds',len(rounds),'terminal',covered.bit_count(),'/48','unguarded added',added,flush=True)
    need(len(ids)==384,'domain size')
    dump(OUT/'guard-proof.json',results)
    summary={'strata':8,'domain_per_stratum':48,'tested_parameter_points':384,'covered':sum(r['terminal_covered_count'] for r in results),
      'membership':dict(member),'new_off_halfturn':new,'previous_off_halfturn':overlap,'even_templates':len(pool),'seed_level':3,
      'elapsed_seconds':round(time.perf_counter()-start,3)}
    dump(OUT/'summary.json',summary);print('FINAL',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':
    import sys
    if sys.argv[1:]==['prepare']:prepare()
    elif sys.argv[1:]==['prove']:main()
    else:raise SystemExit('use prepare or prove')
