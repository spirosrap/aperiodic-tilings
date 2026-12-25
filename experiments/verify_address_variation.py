"""Independent direct patch check of the 12 frozen frame values.
No import from the address-equation producer or any search finder.
"""
import itertools,json,hashlib
from pathlib import Path
from collections import defaultdict,Counter
import verify_four_contact_guard_fiber as V
import verify_twelve_state_criterion as T
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'address-variation'
def need(c,m):
    if not c:raise ValueError(m)
def frame(p):
    odd=[q for q in itertools.permutations(range(4)) if V.parity(q)==-1]
    fr={'0':(0,1,2,3)}
    for v,q in [((0,0,0,0),(0,1,2,3)),((0,0,0,1),(0,1,3,2)),((0,0,1,1),p),((0,1,0,1),(0,1,2,3)),((0,1,1,1),(0,1,3,2))]:
        for k in range(4):
            w=tuple(v[(i-k)%4] for i in range(4));r=tuple((q[(i-k)%4]+k)%4 for i in range(4))
            need(w not in fr or fr[w]==r,'orbit consistency');fr[w]=r
    fr[(1,0,0,0)]=odd[5];fr[(0,0,1,0)]=odd[1]
    return fr
def materialize(ch,d):
    # Recursive actual tile placements, no address-formula generator.
    nodes=[((),(V.I,V.Z))]
    for level in range(d-1,-1,-1):
        nodes=[(p+(i,),V.compose(a,b,2**level)) for p,a in nodes for i,b in enumerate(ch)]
    poses=[p for a,p in nodes]; index={a:i for i,(a,p) in enumerate(nodes)}
    own=V.owner(poses);pairs={}
    for v,i in own.items():
        for delta in V.PLUS:
            w=V.add(v,delta);j=own.get(w)
            if j is not None and i!=j:
                pairs.setdefault((i,j),(v,w));pairs.setdefault((j,i),(w,v))
    contacts={}
    for (i,j),w in pairs.items():
        q=V.rel(poses[i],poses[j])
        if q[1]==V.Z:contacts.setdefault(q,[]).append((i,j))
    return poses,index,pairs,contacts
def eval_witness(P,w):
    poses,idx,pairs,_=P
    l=idx[tuple(w['left'])];r=idx[tuple(w['right'])]
    return poses[l],poses[r],V.rel(poses[l],poses[r]),pairs.get((l,r))
def main():
    m=json.loads((OUT/'manifest.json').read_text());cases=json.loads((OUT/'cases.json').read_text());guards=json.loads((OUT/'address-guards.json').read_text())
    bad=json.loads((OUT/'broken-address.json').read_text());domain=[p for p in itertools.permutations(range(4)) if V.parity(p)==1]
    need(tuple(domain)==V.freeze(m['variable_domain']) and len(cases)==12,'exact full one-variable domain')
    checked=0;proofrows=[];saved={}
    for k,p in enumerate(domain):
        fr=frame(p);ch=V.children(fr);key=tuple(fr[v] for v in ('0',*V.U));h=hashlib.sha256(json.dumps(key,separators=(',',':')).encode()).hexdigest()
        c=cases[k];need(h==c['table_id'] and tuple(c['rep'])==p,'case identity')
        r,u=T.actual(ch);r1=r[(0,1)];r2=set.union(*(r[z] for z in r1));K=set.union(*(u[z] for z in r2))
        need(K==set(V.freeze(c['K'])) and r2==set(V.freeze(c['R2'])),'actual K')
        P={2:materialize(ch,2),3:materialize(ch,3)}
        L2,L3=set(P[2][3]),set(P[3][3])
        need(K<=L3 and not (K-L3),'actual seed missing')
        need(len(K&L2)==c['L2_K_count'] and K-L2==set(V.freeze(c['L3_only_K'])),'L2/L3 exact distinction')
        # Match every active occurrence, independently check claimed guard
        # equality and panel occupancy and its inverse.
        active={};all_active={(s,v) for s in r2 for v in V.U if v[s[0]]==v[s[1]]==0}
        for ob in guards:
            s,v=tuple(ob['state']),tuple(ob['outer_v']);key=(s,v)
            need((k in ob['active_slots'])==(key in all_active),'active guard')
            if k not in ob['active_slots']:continue
            a,b=s;w=tuple(1-x if i==a else x for i,x in enumerate(v))
            # Direct requirement from actual (v,w) parent contact.
            ai=1+V.U.index(v);aj=1+V.U.index(w)
            q=V.rel(ch[ai],V.compose(T.pstate(s,4),ch[aj]))
            need(q in u[s] and q==V.freeze(dict(ob['required_by_slot'])[k]),'required frame')
            covered=False
            for z in ob['witnesses']:
                L,R,act,panel=eval_witness(P[z['depth']],z)
                valid=(L[1]==R[1] and act==q and panel is not None)
                need(valid==(k in z['guard_slots']),'exact witnessed guard (and physical panel)')
                if k in z['covered_slots']:
                    need(valid,'unproved active occurrence');covered=True
                    checked+=1
                    active[key]=q
                    if len(ob['active_slots'])==12 and len(z['guard_slots'])==12 and not proofrows:
                        proofrows.append({'slot':k,'id':h,'depth':z['depth'],'left':z['left'],'right':z['right'],
                                          'L':L,'R':R,'relative':act,'adjacent_cells':panel})
            need(covered,'missing occurrence')
        need(set(active)==all_active and set(active.values())|{V.inverse(q) for q in active.values()}==K,'guard coverage')
        # Compare the specific broken baseline address on the saved baseline
        # and its designated variant in materialized patches.
        if k in (bad['baseline_slot'],bad['variation_slot']):
            z=bad['old_witness'];L,R,act,panel=eval_witness(P[z['depth']],z)
            ob=next(o for o in guards if o['state']==bad['state'] and o['outer_v']==bad['outer_v']);target=V.freeze(dict(ob['required_by_slot'])[k])
            if k==bad['baseline_slot']:
                need(L[1]==R[1] and act==target and panel is not None,'baseline witness')
                print('BASELINE ADDRESS PASS',k,z['left'],z['right'],L[1],act,panel,flush=True)
            else:
                need(L[1]!=R[1] and act!=target,'broken anchor')
                need(L[1]==tuple(bad['failed_left_anchor']) and R[1]==tuple(bad['failed_right_anchor']),'broken anchor evidence mismatch')
                rpl=bad['replacement'];L2p,R2p,act2,pan2=eval_witness(P[rpl['depth']],rpl)
                need(L2p[1]==R2p[1] and act2==target and pan2 is not None,'replacement failed')
                saved={'variation_slot':k,'old_addresses':[z['left'],z['right']],'old_left':L,'old_right':R,'old_actual_relative':act,'old_panel':panel,
                       'target':target,'replacement_depth':rpl['depth'],'replacement_addresses':[rpl['left'],rpl['right']],
                       'replacement_left':L2p,'replacement_right':R2p,'replacement_panel_cells':pan2}
                print('BROKEN OLD ADDRESS PASS; replacement independently present',k,L[1],R[1],target,pan2,flush=True)
        # Every K independently suffices by the direct fixed 4→2→1 schedule.
        T.replay(ch,K,(0,1),r)
        print('PATCH CHECK PASS',k,'L2 K',len(K&L2),'L3 K',len(K&L3),flush=True)
    need(checked==sum(len(o['active_slots']) for o in guards),'covered instance count')
    result={'cases':12,'active_obligations_checked':checked,'all_compact_proofs_replayed':12,'positive_shared_witness_example':proofrows,
            'broken_address_control':saved,'scope':'direct materialized level-two and level-three patch contacts on predeclared 12 points; no closure scan'}
    (OUT/'independent-check.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print('PASS independent direct patches',checked,'active address obligations',flush=True)
if __name__=='__main__':main()
