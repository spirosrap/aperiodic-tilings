"""Check saved algebraic classification against independent 12-point direct patches.
No symbolic classifier imports and no new address or candidate search."""
import itertools,json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
import verify_address_variation as D
import verify_four_contact_guard_fiber as V
import verify_twelve_state_criterion as T
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'address-template-classification'
def need(c,m):
    if not c:raise ValueError(m)
def mul(a,b):return V.compose((a,V.Z),(b,V.Z))[0]
def inv(a):return V.inverse((a,V.Z))[0]
def apply(g,v):return tuple((1 if k>0 else -1)*v[abs(k)-1] for k in g)
def ev(w,p):
    X=tuple(i+1 for i in p);h=V.I
    for q in w:
        t=X if q==1 else inv(X) if q==-1 else tuple(q)
        h=mul(h,t)
    return h
def ex(terms,p):
    v=V.Z
    for w,u in terms:v=V.add(v,apply(ev(w,p),u))
    return v
def dnf(clauses,p):return any(all((p[i]==j)==(op=='=') for i,op,j in c) for c in clauses)
def main():
    original=json.loads((E/'address-variation'/'address-guards.json').read_text())
    rows=json.loads((OUT/'templates.json').read_text());plans=json.loads((OUT/'simplified-cover.json').read_text())
    exp=json.loads((OUT/'summary.json').read_text())
    need(hashlib.sha256((E/'address-variation'/'address-guards.json').read_bytes()).hexdigest()==exp['source_sha256'],'source hash')
    need(len(rows)==80 and len(plans)==len(original)==48,'input count')
    rt={(r['obligation_index'],r['witness_index']):r for r in rows};actual=defaultdict(set)
    counts=Counter();instances=Counter();covered=0;broken=None
    domain=[p for p in itertools.permutations(range(4)) if V.parity(p)==1]
    for slot,p in enumerate(domain):
        fr=D.frame(p);ch=V.children(fr);r,u=T.actual(ch)
        r2=set.union(*(r[z] for z in r[(0,1)]));active={(s,v) for s in r2 for v in V.U if v[s[0]]==v[s[1]]==0}
        P={2:D.materialize(ch,2),3:D.materialize(ch,3)}
        for i,o in enumerate(original):
            s,v=tuple(o['state']),tuple(o['outer_v']);a,b=s;w=tuple(1-x if j==a else x for j,x in enumerate(v))
            q=V.rel(ch[1+V.U.index(v)],V.compose(T.pstate(s,4),ch[1+V.U.index(w)]))
            should_active=(s,v) in active;need(should_active==(slot in o['active_slots']),'active predicate')
            for j,z in enumerate(o['witnesses']):
                c=rt[i,j];need(c['left']==z['left'] and c['right']==z['right'] and c['depth']==z['depth'],'address identity')
                L,R,act,panel=D.eval_witness(P[z['depth']],z)
                need(ev(c['left_frame_word'],p)==L[0] and ev(c['right_frame_word'],p)==R[0] and ev(c['required_frame_word'],p)==q[0],'frame normal form')
                need(ex(c['left_anchor'],p)==L[1] and ex(c['right_anchor'],p)==R[1],'anchor expression')
                diff=tuple(x-y for x,y in zip(L[1],R[1]))
                need(ex(c['anchor_residual'],p)==diff,'anchor residual')
                need(ev(c['rotation_residual'],p)==mul(act[0],inv(q[0])),'relative residual')
                va=(L[1]==R[1]);vr=(act[0]==q[0]);valid=va and vr and panel is not None
                need(va==(slot in c['anchor_slots']) and vr==(slot in c['rotation_slots']),'individual guard')
                need(not vr or va,'claimed redundancy fails')
                need(valid==dnf(c['full_DNF'],p)==(slot in c['valid_slots']),'full simplified guard/actual panel')
                if should_active:
                    need(valid==dnf(c['active_DNF'],p)==(slot in z['guard_slots']),'active simplified guard')
                    if valid:actual[i,j].add(slot)
                    if slot in z['covered_slots']:
                        need(valid,'assigned slot invalid');covered+=1
                if i==6 and j==1 and slot==0:
                    need(not va and not valid and not dnf(c['full_DNF'],p),'broken anchor accepted')
                    broken={'template':[i,j],'slot':slot,'left_anchor':L[1],'right_anchor':R[1],'actual_relative':act,'required':q,
                           'guard_rejected':True}
        print('DIRECT PATCH CLASSIFICATION PASS',slot,flush=True)
    for i,plan in enumerate(plans):
        need(set().union(*(actual[i,j] for j in range(len(original[i]['witnesses']))))==set(original[i]['active_slots']),'union coverage')
        for j,z in enumerate(original[i]['witnesses']):
            c=rt[i,j];counts[c['pattern']]+=1;instances[c['pattern']]+=len(c['covered_slots'])
            private=actual[i,j]-set().union(*(actual[i,k] for k in range(len(original[i]['witnesses'])) if j!=k))
            need(private==set(plan['private_slots'][j]['private_slots']) and private,'irredundancy')
    need(covered==292 and dict(counts)==exp['pattern_pairs'] and dict(instances)==exp['pattern_instances'] and broken is not None,'class accounting')
    report={'slots':12,'records':80,'pair_slot_checks':960,'active_instances':covered,'pattern_pairs':dict(counts),'pattern_instances':dict(instances),
            'indispensable_records_in_saved_pool':80,'broken_anchor':broken,'scope':'actual L2/L3 patches; no new address pairs or candidate tables'}
    (OUT/'independent-check.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    print('PASS independently checked guard cover and every symbolic expression',json.dumps(report,sort_keys=True),flush=True)
if __name__=='__main__':main()
