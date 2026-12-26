"""Classify saved alternating witnesses; no search or new parameter points."""
import json,hashlib
from collections import Counter,defaultdict
from fractions import Fraction
from pathlib import Path
import alternating_recipe_dependencies as Y
import audit_cyclic_independent as A
import address_variation_witnesses as X
import twelve_state_criterion as T
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';SRC=E/'alternating-compact-cover';OUT=E/'alternating-guard-algebra'
I=Y.I;Z=Y.Z;M=tuple(tuple(j+1 for j in a) for a in Y.ALT)
# Klein character index: signs of eigenvalues on Walsh +/- vectors.
W=((1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1))
def need(c,m):
    if not c:raise ValueError(m)
def dump(n,x):(OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def product(*g):
    r=I
    for h in g:r=A.mul(r,h)
    return r
def const(w):
    need(all(isinstance(q,tuple) for q in w),'nonconstant factor')
    return product(*w)
def split(w):
    groups=[[]]
    for q in w:
        if q==1:groups.append([])
        else:groups[-1].append(q)
    return tuple(const(g) for g in groups)
def chi(k,m):
    v=W[k];h=A.act(m,v);need(h==v or h==A.neg(v),'not Klein');return 1 if h==v else -1
def polynomial(e):
    """Symbolically expand X=1/4 sum chi_r(X) w_r w_r^T; no table evaluation."""
    out={}
    for word,v in e.items():
        p={0:tuple(Fraction(x) for x in v)}
        for factor in reversed(word):
            if factor!=1:p={k:A.act(factor,t) for k,t in p.items()};continue
            q=defaultdict(lambda:Z)
            for k,t in p.items():
                for r,w in enumerate(W):
                    coef=sum(x*y for x,y in zip(t,w))/4
                    q[k^r]=A.add(q[k^r],A.times(coef,w))
            p=q
        for k,v in p.items():out[k]=A.add(out.get(k,Z),v)
    out={k:v for k,v in out.items() if v!=Z}
    return out
def serialize(poly):return [[k,[str(x) for x in v]] for k,v in sorted(poly.items())]
def evaluate(poly,m):
    r=Z
    for k,v in poly.items():r=A.add(r,A.times(chi(k,m),v))
    return r
def activation(fr,s):
    # Explicit length-two paths from terminal, labelled by vertices.
    return [(v,w) for v in A.S(4) if not v[0] and not v[1]
        for r in [(fr[v][0],fr[v][1])] for w in A.S(4) if not w[r[0]] and not w[r[1]]
        if (fr[w][r[0]],fr[w][r[1]])==s]
def main():
    OUT.mkdir(parents=True,exist_ok=True);obs=json.loads((SRC/'guard-cover.json').read_text())
    cases=json.loads((SRC/'cases.json').read_text());counts=Counter();rows=[];key_masks=Counter();controls={}
    for oi,o in enumerate(obs):
        k=o['p_slot'];ss=tuple(o['state']);v=tuple(o['outer_v']);w=tuple(1-x if j==ss[0] else x for j,x in enumerate(v))
        i,j=Y.VERTS.index(v),Y.VERTS.index(w);frs=[Y.table(X.DOMAIN[k],a) for a in Y.ALT];ch=A.children(frs[0],4);G=T.pose(ss,4)[0]
        act=[l for l,fr in enumerate(frs) if activation(fr,ss)];need(act==o['active_slots'],'activation')
        if any(z['kind']=='support_free_target_guard' for z in o['witnesses']):key_masks[','.join(map(str,act))]+=1
        target=Y.word(Y.inv(Y.childword(ch,i)),(G,),Y.childword(ch,j))
        for wi,z in enumerate(o['witnesses']):
            if z['kind']=='uniform_support_free':continue
            L,R=tuple(z['left']),tuple(z['right']);hl,tl=Y.address(ch,L);hr,tr=Y.address(ch,R)
            diff=Y.expr(list(tl.items())+[(q,A.neg(t)) for q,t in tr.items()]);res=Y.word(Y.inv(hl),hr,Y.inv(target))
            poly=polynomial(diff);ag=[l for l,m in enumerate(M) if evaluate(poly,m)==Z];rg=[l for l,a in enumerate(Y.ALT) if Y.ev(res,a)==I]
            need([l for l in ag if l in rg and l in act]==z['guard_slots'],'guard mask')
            rr={'record':[oi,wi],'p_slot':k,'state':ss,'v':v,'target_children':[i,j],'depth':z['depth'],'left':L,'right':R,'activation_slots':act,
                'activation_paths':[[l,activation(fr,ss)] for l,fr in enumerate(frs)],
                'left_frame_word':hl,'right_frame_word':hr,'target_word':target,'anchor_difference':Y.as_expr(diff),'anchor_polynomial':serialize(poly),
                'residual_word':res,'anchor_slots':ag,'frame_slots':rg,'guard_slots':z['guard_slots'],'assigned_slots':z['covered_slots']}
            need(target.count(1)==1,'target not single variable')
            if z['kind']=='support_free_target_guard':
                # target C0 X C1; solved uniquely by X=C0^-1 q C1^-1.
                C0,C1=split(target);q=product(A.inv(const(hl)),const(hr));sol=product(A.inv(C0),q,A.inv(C1))
                need(not diff and [l for l,m in enumerate(M) if m==sol]==rg and len(rg)==1,'unique target equation')
                rr.update(kind='constant_witness_unique_target',solution=sol,constant_relative=q,target_factors=[C0,C1])
            elif len(z['guard_slots'])==4:
                # Strong literal cancellation, no involution or cyclic equivariance required for varying last factor.
                need(not set(L[:-1]+R[:-1])&set(Y.VAR) and not diff and not res,'uniform support')
                if R[-1]==j and j in Y.VAR and i not in Y.VAR and not set(L)&set(Y.VAR):
                    B=const(Y.address(ch,R[:-1])[0]);C=const(hl);lhs=product(A.inv(C),B);rhs=product(A.inv(ch[i][0]),G);kind='right_final_cancellation'
                elif L[-1]==i and i in Y.VAR and j not in Y.VAR and not set(R)&set(Y.VAR):
                    B=const(Y.address(ch,L[:-1])[0]);C=const(hr);lhs=product(A.inv(B),C);rhs=product(G,ch[j][0]);kind='left_final_cancellation'
                else:raise ValueError('no literal cancellation')
                need(lhs==rhs and ag==rg==list(range(4)),'literal coefficient mismatch')
                rr.update(kind=kind,fixed_prefix=B,fixed_other_frame=C,coefficient=lhs,target_coefficient=rhs)
            else:
                C0,B,C2=split(res);C=product(A.inv(C0),A.inv(C2));need(len(rg)==2,'non-coset guard')
                # X B X^-1=C. Solutions X0 Z, with Z in centralizer of B inside K.
                X0=M[rg[0]];need(product(X0,B,X0)==C,'representative')
                central=[l for l,m in enumerate(M) if product(m,B)==product(B,m)]
                coset_values={product(X0,M[t]) for t in central}
                coset=[l for l,m in enumerate(M) if m in coset_values]
                need(coset==rg and len(central)==2,'centralizer coset')
                kind='conjugacy_guard_fixed_anchor' if not poly else 'conjugacy_guard_moving_anchor'
                rr.update(kind=kind,conjugacy_B=B,conjugacy_C=C,coset_representative=rg[0],centralizer_slots=central)
                if poly:
                    # The moving-anchor residual has just the trivial and one nontrivial character.
                    need(len(poly)==2 and 0 in poly,'not two character difference')
                    r=next(t for t in poly if t);sign=chi(r,X0);need(A.add(poly[0],A.times(sign,poly[r]))==Z and poly[0]!=Z and ag==rg,'anchor coset')
                    rr.update(anchor_character=r,anchor_required_sign=sign)
            for l,a in enumerate(Y.ALT):
                h,t=X.address_pose(A.children(frs[l],4),L);h2,t2=X.address_pose(A.children(frs[l],4),R);q=X.obligation(frs[l],ss,v)
                need(Y.ev(hl,a)==h and Y.ev(hr,a)==h2 and Y.ev(target,a)==q[0] and q[1]==Z and evaluate(poly,M[l])==A.sub(t,t2),'evaluation consistency')
                need(Y.ev(res,a)==product(A.inv(h),h2,A.inv(q[0])),'frame residual')
            counts[rr['kind']]+=1;counts[rr['kind']+'_assigned']+=len(rr['assigned_slots']);rows.append(rr)
            if rr['kind'] not in controls:
                controls[rr['kind']]=rr['record']
    need(len(rows)==188 and len(cases)==48 and len(set(c['table_id'] for c in cases))==48,'scope')
    groups=defaultdict(list)
    for rr in rows:groups[rr['record'][0]].append(rr)
    paired=[];unique=[]
    for oi,rs in groups.items():
        if all(r['kind'].startswith('conjugacy') for r in rs):
            need(len(rs)==2 and set(rs[0]['guard_slots']).isdisjoint(rs[1]['guard_slots']) and set(rs[0]['guard_slots']+rs[1]['guard_slots'])==set(range(4)), 'complementary guards')
            paired.append({'key':oi,'records':[r['record'] for r in rs],'guards':[r['guard_slots'] for r in rs]})
        elif all(r['kind']=='constant_witness_unique_target' for r in rs):
            need(sorted(r['guard_slots'][0] for r in rs)==rs[0]['activation_slots'],'unique target active cover')
            unique.append({'key':oi,'active_slots':rs[0]['activation_slots'],'records':[r['record'] for r in rs],'solutions':[r['solution'] for r in rs]})
    need(len(paired)==7 and len(unique)==52,'guard grouping')
    dump('guard-groups.json',{'complementary_cosets':paired,'unique_solutions':unique})
    summary={'paired_coset_keys':len(paired),'unique_target_keys':len(unique),'table_points':48,'analyzed_records':len(rows),'counts':dict(counts),'support_free_guard_activation_masks':dict(key_masks),'new_exclusions':0,'cumulative_exclusions':167879,'unclassified':1822777,'scope':'fixed saved 188 records of 488; 48 previously excluded tables, no new scan'}
    dump('records.json',rows);dump('summary.json',summary);dump('control-records.json',controls)
    dump('manifest.json',{'source_sha256':{n:hashlib.sha256((SRC/n).read_bytes()).hexdigest() for n in ('manifest.json','guard-cover.json','cases.json','summary.json')},'domain':{'p':X.DOMAIN,'A':Y.ALT},'walsh_vectors':W})
    print('PASS symbolic identities and guard classification',json.dumps(summary,sort_keys=True))
if __name__=='__main__':main()
