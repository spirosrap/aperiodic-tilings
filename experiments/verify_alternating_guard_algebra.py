"""Replay saved algebra classification with independent direct unit-cell patches.
Does not import word normalizer, guard generator or address finder."""
import json,hashlib
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path
import verify_address_variation as D
import verify_alternating_recipe_dependencies as Y
import verify_four_contact_guard_fiber as V
import verify_twelve_state_criterion as T
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';SRC=E/'alternating-compact-cover';OUT=E/'alternating-guard-algebra'
I,Z=V.I,V.Z
M=tuple(tuple(x+1 for x in a) for a in Y.ALT)
def need(c,m):
    if not c:raise ValueError(m)
def mul(*gs):
    r=I
    for g in gs:r=V.compose((r,Z),(g,Z))[0]
    return r
def inv(g):return V.inverse((g,Z))[0]
def main():
    man=json.loads((OUT/'manifest.json').read_text());need(all(hashlib.sha256((SRC/n).read_bytes()).hexdigest()==h for n,h in man['source_sha256'].items()),'source digests')
    obs=json.loads((SRC/'guard-cover.json').read_text());cases={(c['p_slot'],c['alt_slot']):c for c in json.loads((SRC/'cases.json').read_text())}
    rows={tuple(r['record']):r for r in json.loads((OUT/'records.json').read_text())}
    controls=json.loads((OUT/'control-records.json').read_text());ctrl=defaultdict(list);counts=Counter();ids=set();seen=set();broken_final=None;active_target_control=[]
    # Independent eigenbasis via sign pattern, verify actual row-permutation action.
    W=tuple(tuple(Fraction(x) for x in w) for w in man['walsh_vectors'])
    need(all(sum(x*y for x,y in zip(v,w))==4*(i==j) for i,v in enumerate(W) for j,w in enumerate(W)),'orthogonal basis')
    for k,p in enumerate(Y.P_DOMAIN):
        for l,a in enumerate(Y.ALT):
            fr=Y.frame(p,a);ch=V.children(fr);r,u=T.actual(ch);r2=set.union(*(r[z] for z in r[(0,1)]));K=set.union(*(u[z] for z in r2))
            h=hashlib.sha256(json.dumps(tuple(fr[v] for v in ('0',*V.U)),separators=(',',':')).encode()).hexdigest()
            c=cases[k,l];need(h==c['table_id'] and h not in ids and K==set(V.freeze(c['K'])),'table ID and K');ids.add(h)
            patches={d:D.materialize(ch,d) for d in (2,3)};need(K<=set(patches[3][3]),'missing seed')
            covered={};ct=Counter();actual_keys={(s,v) for s in r2 for v in V.U if not v[s[0]] and not v[s[1]]}
            for oi,o in enumerate(obs):
                if o['p_slot']!=k:continue
                s,v=tuple(o['state']),tuple(o['outer_v']);w=tuple(1-x if j==s[0] else x for j,x in enumerate(v));i,j=1+V.U.index(v),1+V.U.index(w)
                G=T.pstate(s,4)[0];q=V.rel(ch[i],V.compose(T.pstate(s,4),ch[j]));active=s in r2
                need(active==(l in o['active_slots']),'activation')
                for wi,z in enumerate(o['witnesses']):
                    P=patches[z['depth']];L,R,pose,panel=D.eval_witness(P,z)
                    valid=L[1]==R[1] and pose==q and panel is not None
                    need((active and valid)==(l in z['guard_slots']),'stored guard')
                    if l in z['covered_slots']:
                        need(valid and (s,v) not in covered,'assignment');covered[s,v]=q
                    if (oi,wi) not in rows:continue
                    row=rows[oi,wi];seen.add((oi,wi,l));kind=row['kind'];counts['record_slot_checks']+=1
                    anchor=L[1]==R[1];frame=pose[0]==q[0]
                    need(anchor==(l in row['anchor_slots']) and frame==(l in row['frame_slots']) and active==(l in row['activation_slots']),'separate predicates')
                    need(q[1]==Z and sum(x<0 for x in q[0])==1,'target geometry')
                    need(not (anchor and frame) or panel is not None,'actual missing panel')
                    # Independently calculate activation using actual child maps and direct R, then validate paths.
                    paths=[]
                    for x in V.U:
                        if x[0] or x[1]:continue
                        t=fr[x][0],fr[x][1]
                        for y in V.U:
                            if not y[t[0]] and not y[t[1]] and (fr[y][t[0]],fr[y][t[1]])==s:paths.append((x,y))
                    need(V.freeze(dict(row['activation_paths'])[l])==tuple(paths) and active==bool(paths),'activation paths')
                    if kind.endswith('final_cancellation'):
                        # Reconstruct fixed prefixes by direct poses and divide by actual final child.
                        if kind.startswith('right'):
                            B=mul(R[0],inv(ch[j][0]));C=L[0];a0=mul(inv(C),B);a1=mul(inv(ch[i][0]),G)
                        else:
                            B=mul(L[0],inv(ch[i][0]));C=R[0];a0=mul(inv(B),C);a1=mul(G,ch[j][0])
                        need(a0==a1==V.freeze(row['coefficient'])==V.freeze(row['target_coefficient']) and B==V.freeze(row['fixed_prefix']) and C==V.freeze(row['fixed_other_frame']),'direct final coefficient')
                        need(anchor and frame,'uniform identity')
                    elif kind=='constant_witness_unique_target':
                        C0,C1=V.freeze(row['target_factors']);sol=mul(inv(C0),pose[0],inv(C1))
                        need(mul(C0,M[l],C1)==q[0] and sol==V.freeze(row['solution']) and (sol==M[l])==frame,'unique target guard')
                    else:
                        B,C=V.freeze(row['conjugacy_B']),V.freeze(row['conjugacy_C']);X=M[l]
                        need((mul(X,B,X)==C)==frame,'direct conjugacy equality')
                        X0=M[row['coset_representative']];central=mul(X0,X)
                        need((mul(central,B)==mul(B,central))==frame and (mul(X,B)==mul(B,X))==(l in row['centralizer_slots']),'coset centralizer')
                    # Check character polynomial using explicit vector actions from independently defined group.
                    diff=[Fraction(0)]*4
                    for idx,vec in row['anchor_polynomial']:
                        w=W[idx];act=Y.apply(M[l],w);need(act==w or act==tuple(-x for x in w),'eigenvector')
                        sign=1 if act==w else -1
                        diff=[x+sign*Fraction(y) for x,y in zip(diff,vec)]
                    need(tuple(diff)==tuple(x-y for x,y in zip(L[1],R[1])),'anchor polynomial versus direct geometry')
                    if kind=='constant_witness_unique_target' and len(row['activation_slots'])==4 and not active_target_control and not valid:
                        active_target_control.append({'record':[oi,wi],'p_slot':k,'alt_slot':l,'active':active,'left_pose':L,'right_pose':R,'relative':pose,'target':q,'panel':panel})
                    if kind=='right_final_cancellation' and controls[kind]==[oi,wi] and l==0:
                        broken={**z,'right':[*z['right'][:-1],6]};bL,bR,bq,bpanel=D.eval_witness(P,broken)
                        need(bL[1]!=bR[1] and bq!=q,'deliberately changed final digit did not break contact')
                        broken_final={'record':[oi,wi],'p_slot':k,'alt_slot':l,'left':broken['left'],'right':broken['right'],'required_final_child':j,'actual_final_child':6,'left_pose':bL,'right_pose':bR,'relative':bq,'target':q,'panel':bpanel}
                    if controls[kind]==[oi,wi]:
                        ct[kind]+=1
                        ctrl[kind].append({'record':[oi,wi],'p_slot':k,'alt_slot':l,'active':active,'anchor_match':anchor,'frame_match':frame,'left_pose':L,'right_pose':R,'relative':pose,'target':q,'panel':panel,'valid':valid})
            need(set(covered)==actual_keys and set(covered.values())|{V.inverse(q) for q in covered.values()}==K,'all 488 record cover')
            T.replay(ch,K,(0,1),r);counts['negative_certificates_replayed']+=1
        print('PASS independently built patches p',k,flush=True)
    need(len(seen)==188*4 and len(ids)==48 and set(ids)=={c['table_id'] for c in cases.values()},'exact dedup and coverage')
    for kind,rs in ctrl.items():
        need(len(rs)==4 and any(r['valid'] for r in rs),'positive control')
        if kind.startswith('conjugacy') or kind=='constant_witness_unique_target':need(any(not r['valid'] for r in rs),'broken control')
    need(broken_final is not None and active_target_control,'extra controls')
    result={'deliberately_changed_final_child':broken_final,'active_wrong_target_control':active_target_control,'counts':dict(counts),'new_exclusions':0,'all_ids_already_in_compact_cover':True,'controls':ctrl,'scope':'same 48 tables, independent patches, all 488 records, no new address or closure search'}
    (OUT/'independent-check.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print('PASS direct patch and negative proof replay',json.dumps(counts,sort_keys=True),flush=True)
if __name__=='__main__':main()
