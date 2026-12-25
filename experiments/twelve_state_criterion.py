"""Formula-only comparison on the two saved 384-table fibers, not a search."""
import itertools,json,hashlib
from collections import Counter
from pathlib import Path
import audit_cyclic_independent as A
import four_contact_guard_fiber as F
from full_singleton_relaxation import hash_key
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'twelve-state-criterion'
S=tuple(itertools.permutations(range(4),2));Z=(0,0,0,0);REF=(0,3,2,1)
def need(c,m):
    if not c:raise ValueError(m)
def pose(s,m):
    a,b=s
    return tuple(-i-1 if i in s else i+1 for i in range(4)),tuple(m if i==a else 0 for i in range(4))
def R(fr,s):
    a,b=s
    return {(fr[v][a],fr[v][b]) for v in A.S(4) if v[a]==v[b]==0}
def U(fr,s):
    a,b=s;E_b=tuple(-i-1 if i==b else i+1 for i in range(4));out=set()
    for v in A.S(4):
        if v[b]:continue
        w=tuple(1-x if i==a else x for i,x in enumerate(v))
        pv,pw=tuple(i+1 for i in fr[v]),tuple(i+1 for i in fr[w])
        out.add((A.mul(A.inv(pv),A.mul(E_b,pw)),Z))
    need(all(A.revert(q) in out for q in out),'inverse seed set')
    return out
def posemap(g,p):
    r,t=p;out=[0]*4;u=[0]*4
    for i,x in enumerate(r):
        out[g[i]]=(1 if x>0 else -1)*(g[abs(x)-1]+1);u[g[i]]=t[i]
    return tuple(out),tuple(u)
def seed_at(rec,k):
    return {A.freeze(q) for q,m in rec['seed_guards'] if int(m,16)&(1<<k)}
def calc(fr,seed,terminal,kind,tid,source_id):
    r={s:R(fr,s) for s in S};u={s:U(fr,s) for s in S}
    r1=r[terminal];r2=set.union(*(r[x] for x in r1));K=set.union(*(u[x] for x in r2));W=set.union(*u.values())
    need(W<=seed and K<=seed,'saved global or local seed missing')
    need(all(set.union(*(u[x] for x in set.union(*(r[y] for y in r[s]))))<=seed for s in S),'all terminal axes')
    return {'fiber':kind,'id':tid,'source_id':source_id,'terminal_state':terminal,'R1':sorted(r1),'R2':sorted(r2),
        'K':sorted(K),'global_seed_count':len(W),'compact_seed_count':len(K),'irrelevant_global_seeds':len(W-K),
        'compact_aligned_count':len(r1)+len(r2),'guard19':True,'compact':True,'all_12_states':True}
def main():
    OUT.mkdir(exist_ok=True,parents=True)
    source=json.loads((E/'four-contact-guard-fiber'/'guard-proof.json').read_text())
    target={r['source_id']:r for r in A.read_jsonl(E/'coordinate-conjugation'/'reflected-fiber.jsonl')}
    manifest=json.loads((E/'four-contact-guard-fiber'/'manifest.json').read_text())
    pool=A.freeze(manifest['even_parent_pool'])
    need({p for p in pool if max(p[1])==4}=={pose(s,4) for s in S},'first round not 12 states')
    second={pool[l] for l,m in source[0]['rounds'][1]}
    need(len(second)==7,'second round')
    rows=[];example=None
    for rec in source:
        b,i,j=rec['stratum'];s=(0,1) if j==1 else (1,0)
        need({pool[l] for l,m in rec['rounds'][0] if int(m,16)==(1<<48)-1}=={pose(z,4) for z in S},'first round mask')
        for k,(a,t) in enumerate(F.DOMAIN):
            fr=F.table(b,i,j,a,t);h=hash_key(A.table_key(fr));need(h==rec['tables'][k]['id'],'source ID')
            P=seed_at(rec,k);row=calc(fr,P,s,'source',h,h);rows.append(row)
            img=target[h];fr2={A.freeze(v):A.freeze(p) for v,p in img['frames']};h2=hash_key(A.table_key(fr2));need(h2==img['target_id'],'target ID')
            s2=tuple(REF[x] for x in s);P2={posemap(REF,q) for q in P}
            row2=calc(fr2,P2,s2,'reflected',h2,h);rows.append(row2)
            need({posemap(REF,q) for q in row['K']}==set(row2['K']),'compact seed covariance')
            if example is None:
                K=set(row['K']);W=set.union(*(U(fr,z) for z in S));unused=sorted(W-K)[0]
                weak=P-{unused,A.revert(unused)}
                need(K<=weak and not W<=weak,'strictness subset')
                broken=sorted(K)[0];weak2=P-{broken,A.revert(broken)}
                need(not K<=weak2,'broken compact premise')
                example={'table_id':h,'stratum':[b,i,j],'k':k,'state':s,'R1':row['R1'],'R2':row['R2'],
                    'compact_seed_set':sorted(K),'global_seed_set':sorted(W),'removed_global_seed':unused,
                    'removed_global_inverse':A.revert(unused),'global_missing_states':[z for z in S if not U(fr,z)<=weak],
                    'removed_required_seed':broken,'removed_required_inverse':A.revert(broken),
                    'compact_missing_states':[z for z in row['R2'] if not U(fr,z)<=weak2],
                    'interpretation':'Both are inverse-closed subsets of actual L3; strictness is of initial-seed predicates, not different exact L3 tables.'}
    need(len(rows)==768 and len({r['id'] for r in rows})==768,'coverage')
    for r in rows:
        selected=second if r['fiber']=='source' else {posemap(REF,p) for p in second}
        need(all(pose(t,2) in selected for t in r['R1']),'saved seven-pose terminal dependency')
    (OUT/'per-table.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows))
    (OUT/'strictness-and-broken.json').write_text(json.dumps(example,sort_keys=True,indent=2)+'\n')
    summary={'saved_tables':len(rows),'source':384,'reflected':384,'guard19_true':len(rows),'compact_true':len(rows),'all_12_states_true':len(rows),'saved_second_round_covers_R1':len(rows),
      'R1_size':dict(Counter(len(r['R1']) for r in rows)),'R2_size':dict(Counter(len(r['R2']) for r in rows)),
      'aligned_count':dict(Counter(r['compact_aligned_count'] for r in rows)),
      'compact_seed_count_range':[min(r['compact_seed_count'] for r in rows),max(r['compact_seed_count'] for r in rows)],
      'global_seed_count_range':[min(r['global_seed_count'] for r in rows),max(r['global_seed_count'] for r in rows)],
      'strict_seed_subset_cases':sum(r['irrelevant_global_seeds']>0 for r in rows),'new_tables':0}
    (OUT/'summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
    print('PASS saved-proof formula checks',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
