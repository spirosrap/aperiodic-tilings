"""Bounded one-orbit address proof, no coarsening search.
One saved baseline, all 12 values of the adjacent weight-two representative.
"""
import itertools,json,hashlib
from collections import defaultdict,Counter
from pathlib import Path
import audit_cyclic_independent as A
import independent_singletons_pilot as B
import four_contact_guard_fiber as F
import twelve_state_criterion as T
from audit_singleton_relaxation import singleton,ODD
from full_singleton_relaxation import hash_key
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'address-variation'
S=(0,1);BASE=(0,3,1,2);ALT,TRIPLE=F.DOMAIN[0]
DOMAIN=tuple(B.DATA[2][2]);BASE_ID='f04b8f0687c7096904ee79587a130656433876adf3c7f9c992a0c28befc64264'
def need(x,m):
    if not x:raise ValueError(m)
def dump(n,x):(OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def table(p):
    fr=A.build_table(B.GROUP,B.DATA,(B.DATA[0][2][0],F.FIXED_E3,p,ALT,TRIPLE))
    fr[singleton(0)]=ODD[5];fr[singleton(2)]=ODD[1]
    return fr
def address_pose(ch,address):
    h=A.eye(4);t=A.zeros(4)
    for k,index in enumerate(address):
        g,u=ch[index]
        t=A.add(t,A.act(h,A.times(2**(len(address)-1-k),u)));h=A.mul(h,g)
    return h,t
def witnesses(ch,m):
    buckets=defaultdict(list)
    for a in itertools.product(range(16),repeat=m):
        h,t=address_pose(ch,a);buckets[t].append((a,h))
    out=defaultdict(list)
    for t,rows in buckets.items():
        for (a,h),(b,k) in itertools.permutations(rows,2):
            q=A.mul(A.inv(h),k)
            # Equal anchors: exactly one negative row gives a genuine panel.
            if sum(x<0 for x in q)==1:out[(q,A.zeros(4))].append((a,b))
    return out
def obligation(fr,s,v):
    a,b=s;w=tuple(1-x if i==a else x for i,x in enumerate(v))
    flip=tuple(-i-1 if i==b else i+1 for i in range(4))
    p=tuple(i+1 for i in fr[v]);q=tuple(i+1 for i in fr[w])
    return A.mul(A.inv(p),A.mul(flip,q)),A.zeros(4)
def main():
    OUT.mkdir(exist_ok=True,parents=True)
    baseline=table(BASE);need(hash_key(A.table_key(baseline))==BASE_ID,'source baseline')
    need(len(DOMAIN)==12 and BASE in DOMAIN,'bounded slot domain')
    dump('manifest.json',{'baseline_id':BASE_ID,'baseline_stratum':[0,5,1],'baseline_free_domain_index':0,
       'fixed_e3':F.FIXED_E3,'alternative_rep':'0011','variable_domain':DOMAIN,'baseline_slot':DOMAIN.index(BASE),
       'fixed_alt':ALT,'fixed_triple':TRIPLE,'terminal':S,'scope':'12 values of one representative only; no parent closure search'})
    old={r['table_id'] for folder in ('independent-singletons','four-hard-bases') for r in A.read_jsonl(E/folder/'tables.jsonl')}
    known_guard={r['id'] for r in A.read_jsonl(E/'twelve-state-criterion'/'per-table.jsonl')}
    cases=[];frames=[];obs=defaultdict(dict);guards=defaultdict(lambda:defaultdict(int));data=[]
    for slot,p in enumerate(DOMAIN):
        fr=table(p);ch=A.children(fr,4);frames.append((fr,ch));tid=hash_key(A.table_key(fr))
        r1=T.R(fr,S);r2=set.union(*(T.R(fr,r) for r in r1))
        K=set.union(*(T.U(fr,r) for r in r2))
        L2=witnesses(ch,2);L3=witnesses(ch,3);need(set(L2)<=set(L3),'level monotonicity')
        need(not (K-set(L3)),'missing compact seed in this case')
        # One oriented requirement per flip pair, inverse automatic.
        local=[]
        for u in sorted(r2):
            a,b=u
            for v in A.S(4):
                if v[a] or v[b]:continue
                q=obligation(fr,u,v);key=(u,v);obs[key][slot]=q
                local.append(q)
                for m,L in ((2,L2),(3,L3)):
                    for x,y in L.get(q,[]):guards[key][(m,x,y)]|=1<<slot
        need(set(local)|{A.revert(q) for q in local}==K,'oriented obligations cover compact set')
        cases.append({'slot':slot,'rep':p,'table_id':tid,'already_excluded_by_pilot_or_guard':tid in old|known_guard,
          'R1':sorted(r1),'R2':sorted(r2),'K':sorted(K),'L2_K_count':len(K&set(L2)),'L3_K_count':len(K&set(L3)),
          'L3_only_K':sorted(K-set(L2)),'missing_from_L3':sorted(K-set(L3))})
        print('CASE',slot,len(K),'L2',len(K&set(L2)),'L3',len(K&set(L3)),flush=True)
    # Greedy cover over *fixed address pairs*, whose target relative frame can vary.
    # A certificate stores each pair's exact guard restricted to active obligations.
    for key,by_slot in sorted(obs.items()):
        active=sum(1<<slot for slot in by_slot);remaining=active;chosen=[]
        while remaining:
            cand=sorted(guards[key].items(),key=lambda z:(-(z[1]&remaining).bit_count(),z[0]))
            (m,x,y),guard=cand[0];need(guard&remaining,'uncovered obligation')
            use=guard&remaining;remaining&=~guard
            evals=[]
            for k in sorted(by_slot):
                if guard>>k&1:
                    fr,ch=frames[k];hx,tx=address_pose(ch,x);hy,ty=address_pose(ch,y)
                    q=(A.mul(A.inv(hx),hy),A.act(A.inv(hx),A.sub(ty,tx)))
                    need(tx==ty and q==by_slot[k],'guard pose mismatch')
                    evals.append({'slot':k,'anchor':tx,'H_left':hx,'H_right':hy,'required':q})
            chosen.append({'depth':m,'left':x,'right':y,'guard_slots':[k for k in by_slot if guard>>k&1],
              'covered_slots':[k for k in by_slot if use>>k&1],'evaluations':evals})
        data.append({'state':key[0],'outer_v':key[1],'active_slots':sorted(by_slot),'required_by_slot':[[k,q] for k,q in sorted(by_slot.items())],
          'witnesses':chosen})
    dump('cases.json',cases);dump('address-guards.json',data)
    # Show one baseline address witness which fails after a change although a replacement exists.
    broken=None
    for ob in data:
        if 2 not in ob['active_slots']:continue
        u,v=tuple(ob['state']),tuple(ob['outer_v'])
        opts=[w for w in ob['witnesses'] if 2 in w['guard_slots']]
        for w in opts:
            for k in ob['active_slots']:
                if k in w['guard_slots']:continue
                fr,ch=frames[k];x,y=tuple(w['left']),tuple(w['right'])
                hx,tx=address_pose(ch,x);hy,ty=address_pose(ch,y)
                q=(A.mul(A.inv(hx),hy),A.act(A.inv(hx),A.sub(ty,tx)))
                need(tx!=ty or q!=obligation(fr,u,v) or sum(x<0 for x in q[0])!=1,'not broken')
                replacement=next(z for z in ob['witnesses'] if k in z['guard_slots'])
                broken={'state':u,'outer_v':v,'baseline_slot':2,'variation_slot':k,'old_witness':w,'failed_left_anchor':tx,'failed_right_anchor':ty,
                  'failed_actual_relative':q,'target_required':obligation(fr,u,v),'replacement':replacement,
                  'reason':'anchor equality' if tx!=ty else 'relative frame equality' if q[0]!=obligation(fr,u,v)[0] else 'panel condition'}
                break
            if broken:break
        if broken:break
    need(broken is not None,'no broken shared witness')
    dump('broken-address.json',broken)
    cnt=Counter(z['depth'] for d in data for z in d['witnesses'])
    summary={'slots':len(cases),'covered':sum(not r['missing_from_L3'] for r in cases),'obligation_keys':len(data),
      'active_obligation_instances':sum(len(o['active_slots']) for o in data),'selected_witnesses':sum(cnt.values()),'witness_depth_counts':dict(cnt),
      'shared_all_12_obligations':sum(len(o['active_slots'])==12 and any(len(w['guard_slots'])==12 for w in o['witnesses']) for o in data),
      'single_witness_covers_active_slots':sum(len(o['witnesses'])==1 for o in data),'new_exclusions':sum(not c['already_excluded_by_pilot_or_guard'] for c in cases)}
    dump('summary.json',summary);print('FINAL',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
