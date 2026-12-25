"""Validate certificate artifact identities, exact pilot comparison, and
extract a concrete representative diagonal witness with explicit geometry.
"""
import argparse,json,hashlib
from collections import Counter
from pathlib import Path
import audit_cyclic_independent as A
import full_singleton_relaxation as S

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,default=S.WORK);args=p.parse_args()
    out=args.input;rows,man=S.make_rows()
    pilot={}
    for branch,folder in [('identity','diagonal-study'),('halfturn','halfturn-study')]:
        for r in A.read_jsonl(S.ROOT/'evidence'/folder/'z4-survivors.jsonl'):
            fr={A.freeze(k):A.freeze(v) for k,v in r['frames']}
            for f in S.defects(fr):pilot[S.hash_key(A.table_key(f))]=branch
    if len(pilot)!=4356:raise ValueError('pilot family count')
    saved={r['table_id'] for r in A.read_jsonl(S.ROOT/'evidence'/'relaxed-pilot-closure'/'input-tables.jsonl')}
    counts=Counter();pc=Counter();diag_ids=set();seen=set();best=None;digests={}
    for path in sorted((out/'batches').glob('*.jsonl.gz')):
        digests[path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
        for r in S.read_batch(path):
            i=r['index'];row=rows[i]
            if i in seen or r['table_id']!=row[-1]:raise ValueError('duplicate or wrong identity')
            seen.add(i);counts[r['stage']]+=1
            if r['table_id'] in pilot:pc[r['stage']]+=1
            if r['stage']=='diagonal':
                diag_ids.add(r['table_id'])
                if best is None or (len(r['chain']),i)<(len(best['chain']),best['index']):best=r
    final={'enumerated':len(rows),'tested':len(seen),'stage_counts':dict(counts),'pilot_stage_counts':dict(pc),'pilot_tables':len(pilot),'previous_256_hard_pilot_ids':len(saved),'diagonal_ids_equal_previous_256':diag_ids==saved,'diagonal_outside_hard_pilot':len(diag_ids-saved),'prior_hard_pilot_missing_from_diagonal':len(saved-diag_ids),'batch_sha256':digests}
    if len(seen)==len(rows):
        if sum(pc.values())!=4356 or pc!={'inversion-depth2':3724,'inversion-depth3':376,'diagonal':256}:raise ValueError('pilot stage counts differ')
    if best:
        fr=rows[best['index']][4];P=A.full_language(fr,4);ch=A.children(fr,4)
        chain=A.freeze(best['chain']);full=A.lift_chain(ch,4,chain);A.verify_chain(4,ch,P,full)
        steps=[]
        for g,t,pairs in full:
            req=A.requirements(4,ch,g,t)
            steps.append({'parent_signed_axes':g,'translation':t,'touching_child_pairs':pairs,'required_relative_poses':sorted(req),'forced_pose':None if any(x%2 for x in t) else (g,tuple(x//2 for x in t))})
        w={'record':best,'full_frames':list(fr.items()),'P0':sorted(P),'steps':steps,'verification':'exact independent direct-cell replay passed'}
        (out/'representative-witness.json').write_text(json.dumps(w,indent=2)+'\n')
        final['representative_table_id']=best['table_id'];final['representative_index']=best['index'];final['representative_proof_steps']=len(chain);final['representative_final_offset']=chain[-1]
    (out/'summary-audited.json').write_text(json.dumps(final,indent=2,sort_keys=True)+'\n')
    print('AUDIT SUMMARY',json.dumps({k:v for k,v in final.items() if k!='batch_sha256'},sort_keys=True))
if __name__=='__main__':main()
