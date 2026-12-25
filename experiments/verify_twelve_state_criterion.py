"""Direct contact comparison on only the two already certified fibers.
No search/finder imports. Independent interval controls and broken seeds.
"""
import itertools,json,hashlib
from pathlib import Path
from collections import Counter
import verify_four_contact_guard_fiber as V
import verify_coordinate_conjugation as C
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'twelve-state-criterion'
STATES=tuple(itertools.permutations(range(4),2))
def need(c,m):
    if not c:raise ValueError(m)
def pstate(s,m):
    a,b=s;r=list(range(1,5));r[a]*=-1;r[b]*=-1
    t=[0]*4;t[a]=m;return tuple(r),tuple(t)
def decode(q,m):
    g,t=q
    need(all(abs(v)==i+1 for i,v in enumerate(g)) and sum(v<0 for v in g)==2,'not double-sign')
    a=t.index(m);need(sum(t)==m and t.count(0)==3 and g[a]<0,'not positive shifted double-sign')
    b=next(i for i,v in enumerate(g) if v<0 and i!=a);return a,b
def actual(ch):
    r={};u={}
    for s in STATES:
        a,b=s
        d1=V.requirements(ch,pstate(s,1));d2=V.requirements(ch,pstate(s,2));d4=V.requirements(ch,pstate(s,4))
        r[s]={decode(q,1) for q in d1}
        need(d2==frozenset(pstate(x,2) for x in r[s]),'scale2 prerequisite mismatch')
        need(all(t==(0,0,0,0) for g,t in d4) and all(V.inverse(q) in d4 for q in d4),'scale4 not zero/inverse closed')
        u[s]=set(d4)
    return r,u
def direct_clause(fr,ch,r,u):
    # Independent check of stated row-permutation formulas on actual geometry,
    # using direct relative pose algebra rather than the formula generator.
    for s in STATES:
        a,b=s
        expected={(fr[v][a],fr[v][b]) for v in V.U if v[a]==v[b]==0}
        need(r[s]==expected,'R formula')
        # E_b acting between two unsigned coordinate frames.
        eb=tuple(-i-1 if i==b else i+1 for i in range(4));req=set()
        for v in V.U:
            if v[b]:continue
            w=tuple(1-x if k==a else x for k,x in enumerate(v))
            av=(tuple(i+1 for i in fr[v]),V.Z);bw=(tuple(i+1 for i in fr[w]),V.Z)
            req.add(V.rel(av,V.compose((eb,V.Z),bw)))
        need(req==u[s],'U formula')
def replay(ch,seed,s,r):
    r1=r[s];r2=set.union(*(r[t] for t in r1));Q=set(seed)
    for m,states in ((4,r2),(2,r1)):
        add=set()
        for t in states:
            p=pstate(t,m);need(V.requirements(ch,p)<=Q,'aligned missing prerequisite')
            q=pstate(t,m//2);add.update((q,V.inverse(q)))
        Q|=add
    terminal=pstate(s,1)
    need(V.requirements(ch,terminal)<=Q and any(x%2 for x in terminal[1]),'odd premise')
    return len(r1),len(r2)
def main():
    proof=json.loads((E/'four-contact-guard-fiber'/'guard-proof.json').read_text())
    records={r['id']:r for r in V.lines(OUT/'per-table.jsonl')}
    pool=V.freeze(json.loads((E/'four-contact-guard-fiber'/'manifest.json').read_text())['even_parent_pool'])
    second={pool[l] for l,m in proof[0]['rounds'][1]}
    reflected={r['source_id']:r for r in V.lines(E/'coordinate-conjugation'/'reflected-fiber.jsonl')}
    example=json.loads((OUT/'strictness-and-broken.json').read_text());seen=set();controls=[];strict=0
    # Independent closed-interval controls across two differently oriented pairs.
    for s in ((0,1),(2,0)):
        a,b=s
        for m,n in ((1,16),(2,32),(4,64)):
            p=pstate(s,m);v,f,e,pairs=V.interval_control(*p)
            exp={(1+V.U.index(x),1+V.U.index(tuple(1-u if i==a else u for i,u in enumerate(x)))) for x in V.U if x[b]==0} if m==4 else {(1+V.U.index(x),)*2 for x in V.U if x[a]==x[b]==0}
            need(v==0 and f==n and pairs==exp and V.cross(*p)==tuple(sorted(exp)),'closed interval geometry')
            controls.append({'state':s,'scale':m,'volume_pairs':v,'unit_panels':f,'lower_dimensional_pairs':e,'owner_pairs':sorted(pairs)})
            print('BOUNDARY PASS',s,m,'panels',f,'pairs',len(pairs),flush=True)
    support_counts=Counter()
    for rec in proof:
        b,i,j=rec['stratum'];s=(0,1) if j==1 else (1,0)
        for k,(a,t) in enumerate(C.DOMAIN):
            f=V.frame_table(b,i,j,a,t);h=C.hashid(f);need(h==rec['tables'][k]['id'],'source id')
            rp=reflected[h];g=(0,3,2,1);f2=C.frmap(g,f);h2=C.hashid(f2)
            need(h2==rp['target_id'],'reflected id')
            expected_seed={V.freeze(q) for q,m in rec['seed_guards'] if int(m,16)&(1<<k)}
            for fr,tid,terminal,pseed in ((f,h,s,expected_seed),(f2,h2,tuple(g[x] for x in s),{C.posemap(g,p) for p in expected_seed})):
                ch=V.children(fr);P=V.seeds(ch);need(P==pseed,'actual L3 seed identity')
                r,u=actual(ch);direct_clause(fr,ch,r,u)
                r1=r[terminal];r2=set.union(*(r[z] for z in r1));K=set.union(*(u[z] for z in r2));W=set.union(*u.values())
                row=records[tid];need(tid not in seen and V.freeze(row['R1'])==tuple(sorted(r1)) and V.freeze(row['R2'])==tuple(sorted(r2)) and set(V.freeze(row['K']))==K,'artifact relation')
                seen.add(tid);need(W<=P and K<=P and row['global_seed_count']==len(W) and row['compact_seed_count']==len(K),'seed relation')
                qset=second if tid==h else {C.posemap(g,p) for p in second}
                need(all(pstate(z,2) in qset for z in r1),'saved second-round prerequisite')
                need(all(set.union(*(u[z] for z in set.union(*(r[y] for y in r[x]))))<=P for x in STATES),'all states criterion')
                strict+=int(bool(W-K));support_counts[len(r1)+len(r2)]+=1
                if tid==example['table_id']:
                    need(K==set(V.freeze(example['compact_seed_set'])) and W==set(V.freeze(example['global_seed_set'])),'counterexample seed sets')
                    removed=V.freeze(example['removed_global_seed']);weak=P-{removed,V.inverse(removed)}
                    need(K<=weak and not W<=weak and {z for z in STATES if not u[z]<=weak}==set(V.freeze(example['global_missing_states'])),'strictness guard')
                    replay(ch,weak,terminal,r);replay(ch,K,terminal,r)
                    print('STRICTNESS CONTROL PASS compact still works, 19-pose first round fails at',example['global_missing_states'],flush=True)
                    broken=V.freeze(example['removed_required_seed']);bad=P-{broken,V.inverse(broken)}
                    need(not K<=bad and {z for z in r2 if not u[z]<=bad}==set(V.freeze(example['compact_missing_states'])),'broken seed predicate')
                    try:replay(ch,bad,terminal,r)
                    except ValueError as e:print('BROKEN REQUIRED SEED PASS',str(e),example['compact_missing_states'],flush=True)
                    else:raise ValueError('removed prerequisite accepted')
                if k==0 and (b,i,j) in ((0,5,1),(1,10,6)):
                    need(V.explicit_patch(ch,3)==P,'explicit L3 control')
                    c1,c2=replay(ch,K,terminal,r)
                    print('MINIMAL SEED CONTROL PASS',tid[:10],c2,c1,len(K),flush=True)
    need(seen==set(records) and len(seen)==768,'complete saved coverage')
    summary={'saved_tables_verified':len(seen),'guard19_and_compact':len(seen),'all_12_state_guards':len(seen),'saved_second_round_covers_R1':len(seen),'strict_seed_subset_cases':strict,
        'aligned_count':dict(support_counts),'boundary_controls':controls,'positive_minimal_seed_controls':4,
        'broken_controls':['omit globally required but locally irrelevant inverse pair','omit compactly required inverse pair'],
        'scope':'Saved tables and fixed 12-state geometry only; no new search or closure enumeration.'}
    (OUT/'independent-check.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
    print('PASS independent direct geometry and seeds for',len(seen),'saved tables',flush=True)
if __name__=='__main__':main()
