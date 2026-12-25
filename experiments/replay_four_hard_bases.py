"""Replay saved finite witnesses with explicit patch/owner checker, not finder."""
import hashlib,itertools,json,time
from collections import Counter,defaultdict
from pathlib import Path
import audit_cyclic_independent as A
from replay_independent_singletons_pilot import direct_owner,direct_rel,compose,patch,geometry,replay,need

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence'/'four-hard-bases'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(name,obj):(OUT/name).write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
def frame(row):return {A.freeze(k):A.freeze(v) for k,v in row['frames']}
def seeds(ch,depth):
    # For large depth, independently expand boundary contacts inductively
    # using exact actual owner geometry, avoiding exponential patch memory.
    P=patch(ch,min(depth,3))
    if depth<=3:return P
    owner=direct_owner(ch)
    for _ in range(3,depth):
        nxt=set(P)
        for g,t in P:
            req,_=geometry(ch,(g,tuple(2*v for v in t)),owner);nxt|=req
        P=nxt
    return P
def main():
    start=time.perf_counter()
    manifest=json.loads((OUT/'manifest.json').read_text())
    table=A.read_jsonl(OUT/'tables.jsonl');res=A.read_jsonl(OUT/'results.jsonl')
    need(sha(OUT/'tables.jsonl')==manifest['tables_sha256'],'manifest input digest')
    need(sha(OUT/'selection-source-diagonal.jsonl')==manifest['selection_source_sha256'],'selection digest')
    source=A.read_jsonl(OUT/'selection-source-diagonal.jsonl')
    need(len(source)==256 and all(r['stage']=='diagonal' for r in source),'source stage')
    anchors=sorted({r['base_index'] for r in source}-{0,6109})[:4]
    need(anchors==manifest['anchors'],'wrong selection')
    need(len(table)==1152 and len(res)<=1152,'pilot size')
    odd=[p for p in itertools.permutations(range(4)) if A.parity(p)==-1]
    group=[tuple((i+k)%4 for i in range(4)) for k in range(4)]
    data=A.equivariant_choices(group)
    coverage=set();ids=set()
    # Independently recover base from designated orbit choices, verify retained slots and membership.
    for row in table:
        fr=frame(row);i,j=row['choice_indices'];b=('identity','halfturn').index(row['branch'])
        other=next(itertools.islice(itertools.product(*(d[2] for d in data[1:])),row['base_index'],None))
        base=A.build_table(group,data,(data[0][2][b],*other))
        need(fr[(1,0,0,0)]==odd[i] and fr[(0,0,1,0)]==odd[j],'slot mismatch')
        need(all(fr[k]==v for k,v in base.items() if k not in ((1,0,0,0),(0,0,1,0))),'retained frames')
        half=A.conjugate(group[2],fr[(1,0,0,0)])==fr[(0,0,1,0)]
        m='cyclic_control' if fr==base else 'strict_control' if half else 'new_off_halfturn'
        need(m==row['membership'],'membership mismatch')
        h=hashlib.sha256(json.dumps(A.table_key(fr),separators=(',',':')).encode()).hexdigest()
        need(h==row['table_id'] and h not in ids,'ID/duplicate')
        ids.add(h);coverage.add((row['base_index'],row['branch'],i,j))
    need(coverage=={(k,b,i,j) for k in anchors for b in ('identity','halfturn') for i in range(12) for j in range(12)},'coverage')
    prior={r['table_id'] for r in A.read_jsonl(ROOT/'evidence'/'independent-singletons'/'tables.jsonl')}
    need(not prior&ids,'overlap previous pilot')
    counts=Counter();struct=[];reps=[];corruption=False
    for row,r in zip(table,res):
        need(all(row[k]==r[k] for k in ('table_id','base_index','branch','choice_indices','membership','old_index')),'result order/identity')
        ch=A.children(frame(row),4);stage=r['stage']
        if stage=='inconclusive':
            counts[stage]+=1;continue
        depth=r['depth'] if stage.startswith('inversion') else r['depth']-1
        base=seeds(ch,depth);need(len(base)==r['initial_language_size'],'seed size')
        chain=A.freeze(r['chain']);expanded=replay(ch,base,chain,stage)
        counts[stage]+=1
        # Every initial requirement actually used, and its support in the
        # actual contacting child pairs, is available for structural study.
        acquired=set();seed=set();seed_children=set();step_pairs=[]
        for st in expanded:
            needset={A.freeze(q) for q in st['requirements']}
            for q in needset-acquired:seed.add(q)
            for p in st['touching_pairs']:
                q=A.freeze(p['relative'])
                if q in base and q not in acquired:seed_children.update(p['children'])
            step_pairs.append([p['children'] for p in st['touching_pairs']])
            if st['conclusion'] is not None:
                q=A.freeze(st['conclusion']);acquired.add(q);acquired.add(direct_rel(q,((1,2,3,4),(0,0,0,0))))
        need(seed<=base,'non-base seed')
        struct.append({'table_id':r['table_id'],'base_index':r['base_index'],'branch':r['branch'],'membership':r['membership'],'stage':stage,'chain_length':len(chain),
             'seed_contact_count':len(seed),'seed_child_indices':sorted(seed_children),'terminal_parent':chain[-1],
             'terminal_child_pairs':step_pairs[-1],'chain_parent_poses':chain,'step_child_pairs':step_pairs})
        if stage in ('diagonal','signed-cyclic'):
            reps.append({'table':row,'record':r,'explicit_seed_patch_level':depth,'seed_contacts':sorted(base),'steps':expanded})
        if not corruption and row['membership']=='new_off_halfturn':
            for bad_base,bad_chain,label in [(set(),chain,'empty seed language'),(base,chain[:-1],'missing odd terminal')]:
                try:replay(ch,bad_base,bad_chain,stage)
                except ValueError:print('CORRUPTION CONTROL PASS',label,flush=True)
                else:raise ValueError('corrupt proof accepted')
            corruption=True
        if sum(counts.values())%144==0:print('REPLAY',sum(counts.values()),dict(counts),flush=True)
    summary=json.loads((OUT/'summary.json').read_text());need(dict(counts)==summary['stage_counts'],'stage counts')
    (OUT/'witness-structure.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in struct))
    (OUT/'expanded-hard-witnesses.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in reps))
    print('PASS independent replay',dict(counts),'coverage',len(res),'rejected proof count',len(struct),'seconds',round(time.perf_counter()-start,3),flush=True)
if __name__=='__main__':main()
