"""Fixed-recipe dependency audit: 12 p values x 4 alternating values.
No address search, no full or restricted C1 scan."""
import itertools,json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
import audit_cyclic_independent as A
import independent_singletons_pilot as B
import four_contact_guard_fiber as F
import address_variation_witnesses as X
import synthesize_three_key_recipes as S
import twelve_state_criterion as T
from audit_singleton_relaxation import singleton,ODD
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'alternating-recipe-dependencies'
ALT=tuple(B.DATA[3][2]);VERTS=('central',*A.S(4));I=A.eye(4);Z=A.zeros(4);VAR={6:0,11:1}
def need(x,m):
    if not x:raise ValueError(m)
def table(p,a):
    fr=A.build_table(B.GROUP,B.DATA,(B.DATA[0][2][0],F.FIXED_E3,p,a,X.TRIPLE))
    fr[singleton(0)]=ODD[5];fr[singleton(2)]=ODD[1];return fr
def word(*words):
    # X is a member of Klein four: X^-1 = X; X²=I.
    out=[]
    for q in (x for w in words for x in w):
        if isinstance(q,tuple):
            if q==I:continue
            if out and isinstance(out[-1],tuple):
                q=A.mul(out.pop(),q)
                if q==I:continue
            out.append(q)
        elif out and out[-1]==1:out.pop()
        else:out.append(1)
    return tuple(out)
def inv(w):return word(tuple(A.inv(q) if isinstance(q,tuple) else 1 for q in reversed(w)))
def childword(ch,i):
    if i not in VAR:return word((ch[i][0],))
    v=VERTS[i];k=VAR[i];C=tuple((j-k)%4+1 for j in range(4))
    return word((tuple(-j-1 if v[j] else j+1 for j in range(4)),),(C,),(1,),(A.inv(C),))
def term(w,v):
    while w:
        z=w[-1]
        if isinstance(z,tuple):w=w[:-1];v=A.act(z,v)
        elif len(set(v))==1:w=w[:-1]
        else:break
    return w,v
def expr(terms):
    out={}
    for w,v in terms:
        w,v=term(w,v);out[w]=A.add(out.get(w,Z),v)
    return {w:v for w,v in out.items() if v!=Z}
def address(ch,digits):
    H=();terms=[]
    for j,i in enumerate(digits):
        terms.append((H,A.times(2**(len(digits)-j-1),ch[i][1])))
        H=word(H,childword(ch,i))
    return H,expr(terms)
def ev(w,a):
    r=I;M=tuple(i+1 for i in a)
    for x in w:r=A.mul(r,x if isinstance(x,tuple) else M)
    return r
def ex(e,a):
    v=Z
    for w,t in e.items():v=A.add(v,A.act(ev(w,a),t))
    return v
def as_expr(e):return [[w,v] for w,v in sorted(e.items(),key=lambda kv:repr(kv[0]))]
def invariant(e):return all(not w for w in e)
def main():
    OUT.mkdir(exist_ok=True,parents=True)
    source=E/'three-key-address-recipes'/'recipes.json'
    recipes=json.loads(source.read_text());selected={(r['key'],r['slot']):r for r in json.loads((E/'three-key-address-recipes'/'selected-witnesses.json').read_text())}
    manifest={'p_domain':X.DOMAIN,'alternating_domain':ALT,'fixed_e3':F.FIXED_E3,'fixed_triple':X.TRIPLE,'fixed_singletons':[5,1],'outer_zero_branch':'identity','recipe_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'scope':'48 frame parameter points; only fixed 36 local recipe instances at 4 alternating values; no closure or address search'}
    (OUT/'manifest.json').write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n')
    rows=[];details=[];all_cases=[];counter=Counter()
    for spec in recipes:
        s,v=tuple(spec['state']),tuple(spec['outer_v']);w=tuple(1-x if i==s[0] else x for i,x in enumerate(v))
        need(v not in (VERTS[6],VERTS[11]) and w not in (VERTS[6],VERTS[11]),'target depends on alternating orbit')
        for br in spec['branches']:
            m,j=br['depth'],br['omitted']
            for k in br['slots']:
                p=X.DOMAIN[k];digits=tuple(S.digit(f,p) for f in br['digits']);z=list(digits);z.insert(j,None)
                infleft=j==m-1;known=tuple(z[m:] if infleft else z[:m]);prefix=tuple((z[:m] if infleft else z[m:])[:-1])
                fr0=table(p,ALT[0]);ch0=A.children(fr0,4)
                Hk,Tk=address(ch0,known);Hp,Tp=address(ch0,prefix)
                delta=expr(list(Tk.items())+[(w,A.times(-2,v)) for w,v in Tp.items()])
                tau_expr=expr([(word(inv(Hp),w),v) for w,v in delta.items()])
                target=X.obligation(fr0,s,v)
                cases=[];shape_support=[]
                for l,a in enumerate(ALT):
                    fr=table(p,a);ch=A.children(fr,4);r1=T.R(fr,(0,1));r2=set.union(*(T.R(fr,r) for r in r1))
                    # Uniform activation witness using the fixed outer zero, e2 and e3.
                    need((0,1) in r1 and (0,2) in r1 and s in r2,'activation')
                    need(X.obligation(fr,s,v)==target,'required frame changed')
                    hk,tk=X.address_pose(ch,known);hp,tp=X.address_pose(ch,prefix)
                    need(ev(Hk,a)==hk and ex(Tk,a)==tk and ev(Hp,a)==hp and ex(Tp,a)==tp,'symbolic prefix evaluation')
                    tau=ex(tau_expr,a);need(tau==A.act(A.inv(hp),A.sub(tk,A.times(2,tp))),'symbolic inferred translation')
                    hit=[i for i,(_,u) in enumerate(ch) if u==tau]
                    row={'key':spec['key'],'branch':br['value'],'p_slot':k,'alt_slot':l,'p':p,'a':a,'active':True,'R1':sorted(r1),'R2':sorted(r2),
                         'known_address':known,'prefix':prefix,'known_anchor':tk,'inferred_translation':tau,'required_pose':target}
                    if not hit:
                        row.update(status='invalid_inferred_translation',first_broken='inferred translation is not a reference child')
                    else:
                        need(len(hit)==1,'ambiguous')
                        zz=list(z);zz[j]=hit[0];L,R=tuple(zz[:m]),tuple(zz[m:]);hl,tl=X.address_pose(ch,L);hr,tr=X.address_pose(ch,R)
                        q=A.relative((hl,tl),(hr,tr));need(tl==tr,'anchor inference should imply equality')
                        residual=word(inv(address(ch0,L)[0]),address(ch0,R)[0],(A.inv(target[0]),))
                        need(ev(residual,a)==A.mul(q[0],A.inv(target[0])),'relative residual evaluation')
                        row.update(left=L,right=R,inferred_child=hit[0],anchor=tl,left_frame=hl,right_frame=hr,actual_pose=q,rotation_residual=residual,
                         status='valid' if q==target else 'wrong_relative_frame',
                         first_broken=None if q==target else 'relative frame differs from target')
                    if l==0:
                        base=selected[spec['key'],k];need(row['status']=='valid' and tuple(base['left'])==row['left'] and tuple(base['right'])==row['right'],'source recipe changed')
                    cases.append(row);all_cases.append(row);counter[row['status']]+=1
                base=cases[0];base_support=set(base['left']+base['right'])&set(VAR)
                const_address=all(c.get('left')==base['left'] and c.get('right')==base['right'] for c in cases)
                const_known_anchor=all(c['known_anchor']==base['known_anchor'] for c in cases)
                all_valid=all(c['status']=='valid' for c in cases)
                details.append({'key':spec['key'],'branch':br['value'],'p_slot':k,'known_address':known,'prefix':prefix,
                  'inferred_side':'left' if infleft else 'right','known_anchor_expr':as_expr(Tk),'inferred_translation_expr':as_expr(tau_expr),
                  'formal_known_anchor_constant':invariant(Tk),'formal_inferred_translation_constant':invariant(tau_expr),
                  'base_address_support':sorted(base_support),'structural_support_free':not base_support,
                  'addresses_constant_all_four':const_address,'known_anchor_constant_all_four':const_known_anchor,
                  'valid_alt_slots':[r['alt_slot'] for r in cases if r['status']=='valid'],
                  'first_changed_failure':next((r['alt_slot'] for r in cases if r['status']!='valid'),None)})
                need((not base_support)==all_valid,'unexpected all-four result; distinguish cancellation')
                need(const_address==all_valid,'unexpected constant address result')
    need(len(details)==36 and len(all_cases)==144,'scope')
    for spec in recipes:
        for br in spec['branches']:
            c=[r for r in all_cases if r['key']==spec['key'] and r['branch']==br['value']]
            rows.append({'key':spec['key'],'branch_axis':spec['axis'],'branch_value':br['value'],'slots':br['slots'],
               'status_counts':dict(Counter(r['status'] for r in c)),'all_four_slots':[d['p_slot'] for d in details if d['key']==spec['key'] and d['branch']==br['value'] and len(d['valid_alt_slots'])==4],
               'activation_count':sum(r['active'] for r in c)})
    summary={'table_parameter_points':48,'recipe_instances':144,'p_slot_recipes':36,'status_counts':dict(counter),'all_active':144,
        'all_four_p_slots':sum(len(d['valid_alt_slots'])==4 for d in details),'structural_support_free_p_slots':sum(d['structural_support_free'] for d in details),
        'all_four_branches':sum(r['status_counts']=={'valid':12} for r in rows),'formal_constant_known_anchor_p_slots':sum(d['formal_known_anchor_constant'] for d in details),
        'formal_constant_inferred_translation_p_slots':sum(d['formal_inferred_translation_constant'] for d in details),'new_C1_exclusions':0}
    for name,data in [('cases.json',all_cases),('footprints.json',details),('branch-summary.json',rows),('summary.json',summary)]:
        (OUT/name).write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    print('PASS dependency audit',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
