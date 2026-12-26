"""Independently materialize the same 12 patches, check the twelve piecewise
recipes, compare old witnesses, and refute the narrowly defined unbranched grammar.
No import of recipe synthesizer or equation generator.
"""
import json,itertools,time
from collections import Counter,defaultdict
from pathlib import Path
import verify_address_variation as D
import verify_four_contact_guard_fiber as V
import verify_twelve_state_criterion as T
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'three-key-address-recipes'
DOMAIN=tuple(p for p in itertools.permutations(range(4)) if V.parity(p)==1)
VERTS=tuple(itertools.product((0,1),repeat=4));INDEX={v:i+1 for i,v in enumerate(VERTS)}
PERMS=tuple(itertools.permutations(range(4)))
def need(x,m):
    if not x:raise ValueError(m)
def push(p,v):
    w=[0]*4
    for i,x in enumerate(v):w[p[i]]=x
    return tuple(w)
def inverse(p):return tuple(p.index(i) for i in range(4))
def digit(f,p):
    if f[0]=='C':return f[1]
    _,eps,B,v,c=f;u=push(B,push(p if eps==1 else inverse(p),v))
    return INDEX[tuple(x^y for x,y in zip(u,c))]
def full_grammar():
    sigs={(i,)*12 for i in range(16)}
    for eps,B,v in itertools.product((1,-1),PERMS,VERTS[:-1]):
        images=[push(B,push(p if eps==1 else inverse(p),v)) for p in DOMAIN]
        for c in VERTS:
            sigs.add(tuple(INDEX[tuple(x^y for x,y in zip(u,c))] for u in images))
    return sorted(sigs)
def direct_pairs(P,q):
    poses,idx,panel,contacts=P
    rev={i:a for a,i in idx.items()}
    return [(rev[i],rev[j]) for i,j in contacts.get(q,[])]
def infer(ch,P,depth,omitted,digits):
    z=list(digits);z.insert(omitted,None);L=z[:depth];R=z[depth:]
    need(16 not in digits,'deleted child')
    infleft=omitted==depth-1;known=tuple(R if infleft else L);prefix=tuple((L if infleft else R)[:-1])
    poses,idx,_,_=P[depth];target=poses[idx[known]][1]
    shortposes,shortidx,_,_=P[depth-1];hp,tp=shortposes[shortidx[prefix]]
    tau=V.rel((hp,tuple(2*x for x in tp)),(V.I,target))[1]
    hits=[i for i,(_,t) in enumerate(ch) if t==tau]
    if len(hits)!=1:return None,tau
    z[omitted]=hits[0];return (tuple(z[:depth]),tuple(z[depth:])),tau
def bitset_unsat(rows,omitted,grammar):
    proj=[[r[:omitted]+r[omitted+1:] for r in rr] for rr in rows];n=len(proj[0][0])
    # Each slot retains a bitset of all exact direct-patch witness rows.
    masks=[]
    for k,rr in enumerate(proj):
        bypos=[]
        for j in range(n):
            d=defaultdict(int)
            for i,r in enumerate(rr):d[r[j]]|=1<<i
            bypos.append(d)
        masks.append(bypos)
    domains=[]
    for j in range(n):
        arr=[]
        for f in grammar:
            compat=tuple(masks[k][j].get(f[k],0) for k in range(12))
            if all(compat):arr.append(compat)
        domains.append(tuple(set(arr)))
    count=0
    def go(remaining,state):
        nonlocal count
        count+=1
        if not remaining:return True
        choices={}
        for j in remaining:
            z=set()
            for f in domains[j]:
                after=tuple(a&b for a,b in zip(f,state))
                if all(after):z.add(after)
            if not z:return False
            choices[j]=z
        j=min(choices,key=lambda k:len(choices[k]))
        return any(go(remaining-{j},a) for a in sorted(choices[j]))
    okay=go(set(range(n)),tuple((1<<len(r))-1 for r in proj))
    return not okay,count
def main():
    start=time.perf_counter()
    recipes=json.loads((OUT/'recipes.json').read_text());sel=json.loads((OUT/'selected-witnesses.json').read_text())
    prior=json.loads((E/'address-template-classification'/'templates.json').read_text())
    formula={(r['key'],r['slot']):r for r in sel};need(len(formula)==36,'formula coverage')
    rows={k:{m:[] for m in (2,3)} for k in (6,10,11)};checks=0;ctrl=None;eq=[];oldmatch=0
    for k,p in enumerate(DOMAIN):
        fr=D.frame(p);ch=V.children(fr);P={m:D.materialize(ch,m) for m in (1,2,3)}
        for spec in recipes:
            key=spec['key'];s,v=tuple(spec['state']),tuple(spec['outer_v']);a,b=s;w=tuple(1-x if i==a else x for i,x in enumerate(v))
            q=V.rel(ch[1+V.U.index(v)],V.compose(T.pstate(s,4),ch[1+V.U.index(w)]))
            for m in (2,3):rows[key][m].append([l+r for l,r in direct_pairs(P[m],q)])
            branch=next(z for z in spec['branches'] if z['value']==p[spec['axis']]);need(k in branch['slots'],'branch domain')
            m,j=branch['depth'],branch['omitted'];digits=[digit(f,p) for f in branch['digits']]
            pair,tau=infer(ch,P,m,j,digits);need(pair is not None,'missing inferred digit')
            L,R=pair;pos,idx,panels,_=P[m];left,right=pos[idx[L]],pos[idx[R]]
            need(left[1]==right[1] and V.rel(left,right)==q and (idx[L],idx[R]) in panels,'direct recipe witness')
            saved=formula[key,k];need(tuple(saved['left'])==L and tuple(saved['right'])==R and tuple(saved['inferred_tau'])==tau and V.freeze(saved['required_pose'])==q,'artifact disagreement')
            # Check residual directly as H_R - in matrix-group form H_R=H_L*g.
            need(V.compose(left,q)==right,'anchor/frame equations')
            # Original 25 records cover the same 36 obligations.
            old=next(r for r in prior if r['obligation_index']==key and k in r['covered_slots'])
            oldp=P[old['depth']];l,r=tuple(old['left']),tuple(old['right']);ii,jj=oldp[1][l],oldp[1][r]
            need((ii,jj) in oldp[2] and V.rel(oldp[0][ii],oldp[0][jj])==q,'old witness')
            matches=[r['witness_index'] for r in prior if r['obligation_index']==key and r['depth']==m and tuple(r['left'])==L and tuple(r['right'])==R]
            need(matches==saved['matched_any_old_pair'],'old comparison');oldmatch+=bool(matches)
            eq.append({'key':key,'slot':k,'branch_value':branch['value'],'T_left':left[1],'T_right':right[1],'H_left':left[0],'H_right':right[0],'H_left_times_g':V.compose(left,q)[0],'actual_panel':panels[idx[L],idx[R]]})
            checks+=1
            if k==1 and key==11:
                # Deliberately apply the p(3)=0 branch at identity p(3)=3.
                wrong=next(z for z in spec['branches'] if z['value']==0);need(p[spec['axis']]!=0,'bad control')
                pair2,tau2=infer(ch,P,wrong['depth'],wrong['omitted'],[digit(f,p) for f in wrong['digits']])
                if pair2 is None:ctrl={'slot':k,'key':key,'wrong_branch':0,'actual_p_axis':p[spec['axis']],'inferred_tau':tau2,'failure':'no legal child at inferred anchor'}
                else:
                    d=wrong['depth'];pos2,idx2,panel2,_=P[d];l2,r2=pair2;act=V.rel(pos2[idx2[l2]],pos2[idx2[r2]])
                    need(act!=q or (idx2[l2],idx2[r2]) not in panel2,'unguarded control unexpectedly succeeds')
                    ctrl={'slot':k,'key':key,'wrong_branch':0,'actual_p_axis':p[spec['axis']],'inferred_tau':tau2,'actual_relative':act,'required':q,'failure':'relative frame/panel'}
        print('DIRECT PATCH PASS slot',k,flush=True)
    need(checks==36 and ctrl is not None,'control coverage')
    grammar=full_grammar();need(len(grammar)==5393,'independent grammar size')
    neg=[]
    for spec in recipes:
        key=spec['key']
        for m in (2,3):
            flat=rows[key][m]
            masks=defaultdict(set)
            vv=('central',*V.U)
            for k,rr in enumerate(flat):
                for r in rr:masks[tuple(-1 if i==0 else sum(vv[i]) for i in r)].add(k)
            mx=max(map(len,masks.values()));need(mx==spec['weight_signature_max'][str(m)],'weight bound')
            for j in (m-1,2*m-1):
                unsat,n=bitset_unsat(flat,j,grammar);need(unsat,'unbranched solver disagreement')
                neg.append({'key':key,'depth':m,'omitted':j,'unsat':True,'independent_nodes':n,'max_weight_signature_coverage':mx})
    summary={'direct_recipe_checks':checks,'old_selected_pair_matches':oldmatch,'unbranched_unsat_checks':len(neg),'broken_control':ctrl,
             'seconds':round(time.perf_counter()-start,3),'scope':'same twelve frame tables, three obligations; direct patch geometry only'}
    (OUT/'independent-equations.json').write_text(json.dumps(eq,sort_keys=True,indent=2)+'\n')
    (OUT/'independent-unbranched-check.json').write_text(json.dumps(neg,sort_keys=True,indent=2)+'\n')
    (OUT/'independent-check.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
    print('PASS independent recipe proof, grammar obstructions, broken branch',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
