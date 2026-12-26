"""Independent direct unit-cell proof replay for the same 48 tables.
No import of the cover generator or closure search."""
import json,itertools,hashlib
from collections import Counter,defaultdict
from pathlib import Path
import verify_address_variation as D
import verify_four_contact_guard_fiber as V
import verify_twelve_state_criterion as T
import verify_alternating_recipe_dependencies as Y

ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'alternating-compact-cover'
def need(c,m):
    if not c:raise ValueError(m)
def prior_ids():
    prior=defaultdict(set)
    for folder in ('independent-singletons','four-hard-bases'):
        for r in V.lines(E/folder/'tables.jsonl'):prior[r['table_id']].add(folder)
    for r in V.lines(E/'twelve-state-criterion'/'per-table.jsonl'):prior[r['id']].add('guard-fibers')
    for r in json.loads((E/'address-variation'/'cases.json').read_text()):prior[r['table_id']].add('address-variation')
    return prior
def target(ch,s,v):
    a,b=s;w=tuple(1-x if j==a else x for j,x in enumerate(v))
    return V.rel(ch[1+V.U.index(v)],V.compose(T.pstate(s,4),ch[1+V.U.index(w)]))
def main():
    mp=json.loads((OUT/'manifest.json').read_text());cases=json.loads((OUT/'cases.json').read_text());cover=json.loads((OUT/'guard-cover.json').read_text())
    ctl=json.loads((OUT/'new-state-control.json').read_text());summary=json.loads((OUT/'summary.json').read_text())
    need(V.freeze(mp['p_domain'])==Y.P_DOMAIN and V.freeze(mp['alternating_domain'])==Y.ALT,'bounded domain')
    need(hashlib.sha256((E/'alternating-recipe-dependencies'/'manifest.json').read_bytes()).hexdigest()==mp['source_manifest_sha256'],'source manifest')
    cs={(r['p_slot'],r['alt_slot']):r for r in cases};need(len(cs)==48 and len(cover)==400,'input sizes')
    per_p=defaultdict(list)
    for o in cover:per_p[o['p_slot']].append(o)
    counts=Counter();ids=set();new=[];control=None;direct=[];prior=prior_ids()
    for k,p in enumerate(Y.P_DOMAIN):
        patch={};chset={};rset={};uset={};R2set={};Kset={}
        for l,a in enumerate(Y.ALT):
            fr=Y.frame(p,a);ch=V.children(fr);chset[l]=ch
            # This independent slice is off-half-turn by the fixed e0/e2 frames.
            e0=fr[(1,0,0,0)];e2=fr[(0,0,1,0)];H=(2,3,0,1)
            conj=tuple(H[e0[H.index(i)]] for i in range(4));need(e2!=conj,'outside dedup assumption')
            h=hashlib.sha256(json.dumps(tuple(fr[v] for v in ('0',*V.U)),separators=(',',':')).encode()).hexdigest()
            row=cs[k,l];need(h==row['table_id'] and h not in ids,'table hash');ids.add(h)
            need(sorted(prior[h])==row['prior_exclusions'],'prior proof overlap')
            r,u=T.actual(ch);rset[l]=r;uset[l]=u
            s=(0,1);r1=r[s];r2=set.union(*(r[z] for z in r1));K=set.union(*(u[z] for z in r2));R2set[l]=r2;Kset[l]=K
            need(r1==set(V.freeze(row['R1'])) and r2==set(V.freeze(row['R2'])) and K==set(V.freeze(row['K'])),'exact compact requirements')
            new_states=r2-R2set[0];lost=R2set[0]-r2;extra=K-set.union(*(u[z] for z in R2set[0]))
            need(new_states==set(V.freeze(row['new_states_vs_alt0'])) and lost==set(V.freeze(row['lost_states_vs_alt0'])) and extra==set(V.freeze(row['extra_contacts_from_new_states'])),'new active states')
            counts['new_state_instances']+=len(new_states);counts['lost_state_instances']+=len(lost);counts['tables_changed_states']+=bool(new_states or lost)
            counts['extra_contact_instances_from_new_states']+=len(extra);counts['tables_with_extra_contacts_from_new_states']+=bool(extra)
            patch[l]={d:D.materialize(ch,d) for d in (2,3)}
            L2,L3=set(patch[l][2][3]),set(patch[l][3][3])
            need(len(K&L2)==row['L2_K_count'] and len(K&L3)==row['L3_K_count'] and K-L2==set(V.freeze(row['L3_only_K'])) and K-L3==set(V.freeze(row['missing_L3'])),'exact patch seed set')
            counts['distinct_required_contact_instances']+=len(K);counts['L3_only_contact_instances']+=len(K-L2)
            need(not (K-L3),'unresolved seed (no exclusion)')
            # Replay only the compact 4->2->1 implication using exact direct requirements.
            T.replay(ch,K,s,r)
            counts['excluded']+=1;counts['previously_excluded']+=bool(prior[h]);counts['new_exclusions']+=not prior[h]
            if not prior[h]:new.append(h)
            direct.append({'p_slot':k,'alt_slot':l,'table_id':h,'K_count':len(K),'L3_only':sorted(K-L2),'new_states':sorted(new_states),'status':'compact_C1_failure_replayed'})
            if (k,l)==(ctl['p_slot'],ctl['alt_slot']):
                q=V.freeze(ctl['new_required_contact']);u0=tuple(ctl['new_state']);need(u0 in new_states and q in u[u0] and q in extra,'new-state control premise')
                broken=K-{q,V.inverse(q)}
                try:T.replay(ch,broken,s,r)
                except ValueError as e:
                    control={'p_slot':k,'alt_slot':l,'new_state':u0,'missing_contact':q,'inverse':V.inverse(q),'reason':str(e),'actual_contact_in_L3':q in L3}
                else:raise ValueError('omitted new-state prerequisite not caught')
        # Exact active key sets and guards for all four slots, including inactive evaluations.
        expected={(u,v) for l in range(4) for u in R2set[l] for v in V.U if v[u[0]]==v[u[1]]==0}
        actual_keys={(V.freeze(o['state']),V.freeze(o['outer_v'])) for o in per_p[k]}
        need(expected==actual_keys and len(expected)==len(per_p[k]),'obligation keys')
        counts['obligation_keys']+=len(expected)
        for o in per_p[k]:
            s,v=tuple(o['state']),tuple(o['outer_v']);act={l for l in range(4) if s in R2set[l]};need(act==set(o['active_slots']),'active mask')
            q={l:target(chset[l],s,v) for l in range(4)};tc=len(set(q.values()))==1
            need(tc==o['target_constant_all_four'] and all(q[l]==V.freeze(p) for l,p in o['required_by_slot']),'target guard')
            covered=set();counts['active_obligation_instances']+=len(act)
            for w in o['witnesses']:
                free=not set(w['left']+w['right'])&{6,11}
                kind='uniform_support_free' if free and tc else 'support_free_target_guard' if free else 'variable_frame_guard'
                need(kind==w['kind'],'witness class')
                actual_guard=set()
                for l in range(4):
                    L,R,pose,panel=D.eval_witness(patch[l][w['depth']],w)
                    ev=w['evaluations'][l];valid=L[1]==R[1] and pose==q[l] and panel is not None
                    need(V.freeze(ev['left_pose'])==L and V.freeze(ev['right_pose'])==R and V.freeze(ev['required_pose'])==q[l] and ev['valid']==valid,'exact guarded contact')
                    if valid and l in act:actual_guard.add(l)
                    if kind=='uniform_support_free':need(valid,'support-free uniform failed')
                assigned=set(w['covered_slots'])
                need(actual_guard==set(w['guard_slots']) and assigned<=actual_guard and not covered&assigned,'assigned coverage')
                covered|=assigned;counts['witness_records']+=1;counts['witness_'+kind]+=1;counts['instances_'+kind]+=len(assigned)
            need(covered==act and not o['uncovered_slots'],'uncovered obligation')
        print('DIRECT PATCH + GUARD + COMPACT REPLAY PASS p slot',k,flush=True)
    need(len(ids)==48 and control is not None and set(new)==set(summary['new_excluded_ids']),'complete ids/control')
    for name,val in counts.items():need(val==summary[name],'count mismatch '+name)
    result={'table_points':48,**counts,'new_excluded_ids':new,'broken_new_state_control':control,'scope':'48 explicit L2/L3 patches and fixed compact implication, no full C1 closure search'}
    (OUT/'direct-patch-results.json').write_text(json.dumps(direct,sort_keys=True,indent=2)+'\n')
    (OUT/'independent-check.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print('PASS independent full compact certificate replay',json.dumps({k:v for k,v in result.items() if k!='new_excluded_ids'},sort_keys=True),flush=True)
if __name__=='__main__':main()
