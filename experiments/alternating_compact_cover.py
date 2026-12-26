"""Complete compact-seed witness cover for the declared 12x4 domain only.
No generic C1 closure search; negative proof uses the 12-state theorem."""
import hashlib,itertools,json
from pathlib import Path
from collections import Counter,defaultdict
import audit_cyclic_independent as A
import address_variation_witnesses as X
import alternating_recipe_dependencies as Y
import twelve_state_criterion as T
from full_singleton_relaxation import hash_key
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'alternating-compact-cover';S=(0,1)
def need(c,m):
    if not c:raise ValueError(m)
def dump(n,x):(OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def prior_ids():
    p=defaultdict(set)
    for folder in ('independent-singletons','four-hard-bases'):
        for r in A.read_jsonl(E/folder/'tables.jsonl'):p[r['table_id']].add(folder)
    for r in A.read_jsonl(E/'twelve-state-criterion'/'per-table.jsonl'):p[r['id']].add('guard-fibers')
    for r in json.loads((E/'address-variation'/'cases.json').read_text()):p[r['table_id']].add('address-variation')
    return p
def main():
    OUT.mkdir(exist_ok=True,parents=True);prior=prior_ids()
    dump('manifest.json',{'p_domain':X.DOMAIN,'alternating_domain':Y.ALT,'terminal_state':S,'fixed_e3':Y.F.FIXED_E3,'fixed_triple':X.TRIPLE,
         'fixed_singletons':[5,1],'outer_zero_branch':'identity','source_manifest_sha256':hashlib.sha256((E/'alternating-recipe-dependencies'/'manifest.json').read_bytes()).hexdigest(),
         'scope':'48 tables only; all compact state obligations; explicit L2/L3 addresses; no generic closure search'})
    cases=[];covers=[];stats=Counter();ids=set();control=None
    for k,p in enumerate(X.DOMAIN):
        frames=[];obs=defaultdict(dict);guards=defaultdict(lambda:defaultdict(int));R2base=None;Kbase=None
        for l,a in enumerate(Y.ALT):
            fr=Y.table(p,a);ch=A.children(fr,4);frames.append((fr,ch));tid=hash_key(A.table_key(fr));need(tid not in ids,'duplicate');ids.add(tid)
            # These are strict off-half-turn tables, disjoint from exhaustive cyclic/strict families.
            need(fr[(0,0,1,0)]!=A.conjugate(Y.B.HALF,fr[(1,0,0,0)]),'not off-half-turn')
            r1=T.R(fr,S);r2=set.union(*(T.R(fr,s) for s in r1));K=set.union(*(T.U(fr,s) for s in r2))
            L2=X.witnesses(ch,2);L3=X.witnesses(ch,3)
            missing=K-set(L3)
            if l==0:R2base=set(r2);Kbase=set(K)
            new_states=r2-R2base;lost_states=R2base-r2
            old_states_recomputed=set.union(*(T.U(fr,u) for u in R2base))
            new_unique=K-old_states_recomputed
            stats['extra_contact_instances_from_new_states']+=len(new_unique)
            stats['tables_with_extra_contacts_from_new_states']+=bool(new_unique)
            stats['new_state_instances']+=len(new_states);stats['lost_state_instances']+=len(lost_states)
            stats['tables_changed_states']+=bool(new_states or lost_states)
            stats['distinct_required_contact_instances']+=len(K);stats['L3_only_contact_instances']+=len(K-set(L2))
            oriented=[]
            for u in sorted(r2):
                i,j=u
                for v in A.S(4):
                    if v[i] or v[j]:continue
                    q=X.obligation(fr,u,v);key=(u,v);obs[key][l]=q;oriented.append(q)
                    for m,L in ((2,L2),(3,L3)):
                        for a1,a2 in L.get(q,[]):guards[key][m,a1,a2]|=1<<l
            need(set(oriented)|{A.revert(q) for q in oriented}==K,'oriented requirements')
            row={'p_slot':k,'alt_slot':l,'p':p,'a':a,'table_id':tid,'prior_exclusions':sorted(prior[tid]),
                 'R1':sorted(r1),'R2':sorted(r2),'new_states_vs_alt0':sorted(new_states),'lost_states_vs_alt0':sorted(lost_states),
                 'K':sorted(K),'extra_contacts_from_new_states':sorted(new_unique),'L2_K_count':len(K&set(L2)),'L3_K_count':len(K&set(L3)),'L3_only_K':sorted(K-set(L2)),
                 'missing_L3':sorted(missing),'status':'excluded_by_compact_C1' if not missing else 'unresolved_compact_L3'}
            cases.append(row)
            if control is None and new_states and new_unique:
                q=sorted(new_unique)[0]
                origins=[u for u in sorted(new_states) if q in T.U(fr,u)]
                if origins:
                    control={'p_slot':k,'alt_slot':l,'new_state':origins[0],'new_required_contact':q,'inverse':A.revert(q),
                        'baseline_R2':sorted(R2base),'changed_R2':sorted(r2),'note':'Remove q and inverse from K to break compact chain; q is absent even from recomputing old-state requirements on the changed frame table.'}
            stats['excluded']+=not missing;stats['previously_excluded']+=bool(prior[tid]) and not missing
            stats['new_exclusions']+=not prior[tid] and not missing
            print('CASE',k,l,'states',len(r2),'new',len(new_states),'K',len(K),'L3-only',len(K-set(L2)),'missing',len(missing),flush=True)
        # Per-p guard cover over the four alternating choices. Exact guard
        # preserves active-state distinction and target rotation variation.
        for key,by_slot in sorted(obs.items()):
            u,v=key;active=sum(1<<l for l in by_slot);remaining=active;chosen=[]
            target_all=[X.obligation(fr,u,v) for fr,ch in frames];target_constant=len(set(target_all))==1
            def support(w):return not (set(w[1]+w[2])&{6,11})
            stats['obligation_keys']+=1;stats['active_obligation_instances']+=active.bit_count()
            while remaining:
                available=[(w,mask) for w,mask in guards[key].items() if mask&remaining]
                if not available:break
                # Prefer an algebraically support-free full guard, then largest coverage then support-free and shallow.
                def rank(z):
                    w,g=z
                    return (not(support(w) and target_constant and g&remaining==remaining),-(g&remaining).bit_count(),not support(w),w)
                (m,L,R),guard=min(available,key=rank);assigned=guard&remaining;remaining&=~guard
                sf=support((m,L,R))
                kind='uniform_support_free' if sf and target_constant else 'support_free_target_guard' if sf else 'variable_frame_guard'
                evaluations=[]
                for l,(fr,ch) in enumerate(frames):
                    hl,tl=X.address_pose(ch,L);hr,tr=X.address_pose(ch,R);q=A.relative((hl,tl),(hr,tr))
                    valid=tl==tr and q==target_all[l] and sum(x<0 for x in q[0])==1
                    need((l in by_slot and valid)==bool(guard>>l&1),'exact guard')
                    evaluations.append({'alt_slot':l,'left_pose':(hl,tl),'right_pose':(hr,tr),'required_pose':target_all[l],'valid':valid})
                if kind=='uniform_support_free':need(all(r['valid'] for r in evaluations),'uniform support-free failed')
                chosen.append({'depth':m,'left':L,'right':R,'kind':kind,'guard_slots':[i for i in by_slot if guard>>i&1],
                   'covered_slots':[i for i in by_slot if assigned>>i&1],'evaluations':evaluations})
                stats['witness_records']+=1;stats['witness_'+kind]+=1;stats['instances_'+kind]+=assigned.bit_count()
            stats['uncovered_obligation_instances']+=remaining.bit_count()
            covers.append({'p_slot':k,'state':u,'outer_v':v,'active_slots':sorted(by_slot),'target_constant_all_four':target_constant,
                 'required_by_slot':[[l,q] for l,q in sorted(by_slot.items())],'witnesses':chosen,'uncovered_slots':[l for l in by_slot if remaining>>l&1]})
    need(len(cases)==48 and len(ids)==48 and control is not None,'scope/control')
    dump('cases.json',cases);dump('guard-cover.json',covers);dump('new-state-control.json',control)
    summary={'table_points':48,'p_values':12,'alt_values':4,**stats,
           'R2_sizes':dict(Counter(len(r['R2']) for r in cases)),
           'new_excluded_ids':[r['table_id'] for r in cases if r['status']=='excluded_by_compact_C1' and not r['prior_exclusions']]}
    dump('summary.json',summary);print('FINAL',json.dumps({k:v for k,v in summary.items() if k!='new_excluded_ids'},sort_keys=True),flush=True)
if __name__=='__main__':main()
