"""Finite formula synthesis for three saved obligations on the SAME 12 tables.
Address digits are constants or c XOR B p^eps applied to a fixed vertex.
One last digit is inferred from the equal-anchor equation. No new table search.
"""
import itertools,json,hashlib,time
from pathlib import Path
from collections import Counter
import audit_cyclic_independent as A
import address_variation_witnesses as X

ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'three-key-address-recipes'
KEYS=(6,10,11);DOMAIN=X.DOMAIN;VERTS=tuple(A.S(4));ALLVERTS=tuple(itertools.product((0,1),repeat=4))
INDEX={v:i+1 for i,v in enumerate(ALLVERTS)};PERMS=tuple(itertools.permutations(range(4)));ID=(0,1,2,3)
def need(c,m):
    if not c:raise ValueError(m)
def cost(f):
    return 0 if f[0]=='C' else 1+(f[1]==-1)+(f[2]!=ID)+bool(any(f[4]))
def digit(f,p):
    if f[0]=='C':return f[1]
    _,eps,B,v,c=f
    w=A.move(B,A.move(p if eps==1 else A.perm_inv(p),v))
    return INDEX[tuple(a^b for a,b in zip(w,c))]
def grammar():
    functions={}
    def add(f):
        sig=tuple(digit(f,p) for p in DOMAIN)
        if sig not in functions or (cost(f),f)<(cost(functions[sig]),functions[sig]):functions[sig]=f
    for i in range(16):add(('C',i))
    for eps,B,v,c in itertools.product((1,-1),PERMS,VERTS,ALLVERTS):
        add(('V',eps,B,v,c))
    return functions
def solve(rows,slots,functions):
    # Exact finite CSP. Deduplicate function signatures on the active guard;
    # a deleted-corner digit 16 is automatically filtered by actual witnesses.
    slots=tuple(slots);arity=len(rows[slots[0]][0]) if rows[slots[0]] else 0
    if any(not rows[k] for k in slots):return None,0
    canon={}
    for sig,f in functions.items():
        sub=tuple(sig[k] for k in slots)
        if sub not in canon or (cost(f),f)<(cost(canon[sub]),canon[sub]):canon[sub]=f
    domains=[]
    for pos in range(arity):
        allowed=[{r[pos] for r in rows[k]} for k in slots]
        ds=[f for f in canon if all(x in vals for x,vals in zip(f,allowed))]
        domains.append(sorted(ds,key=lambda f:(cost(canon[f]),canon[f])))
    if not all(domains):return None,0
    best=None;nodes=0
    def go(rem,sol,rr,total):
        nonlocal best,nodes
        nodes+=1
        if best is not None and total>=best[0]:return
        if not rem:
            best=(total,tuple(sol[i] for i in range(arity)));return
        ds={}
        for i in sorted(rem):
            allowed=[{x[i] for x in r} for r in rr]
            ds[i]=[f for f in domains[i] if all(x in vals for x,vals in zip(f,allowed))]
            if not ds[i]:return
        i=min(ds,key=lambda j:(len(ds[j]),j))
        for f in ds[i]:
            rr2=[[x for x in r if x[i]==val] for val,r in zip(f,rr)]
            go(rem-{i},{**sol,i:canon[f]},rr2,total+cost(canon[f]))
    go(set(range(arity)),{},[rows[k] for k in slots],0)
    return best,nodes
def project(rows,omitted):
    return [[r[:omitted]+r[omitted+1:] for r in rr] for rr in rows]
def infer(ch,depth,omitted,digits):
    # The missing final digit is uniquely determined by anchor equality.
    z=list(digits);z.insert(omitted,None);L=z[:depth];R=z[depth:]
    infer_left=omitted==depth-1
    known=tuple(R if infer_left else L);prefix=tuple((L if infer_left else R)[:-1])
    H,T=X.address_pose(ch,prefix);_,target=X.address_pose(ch,known)
    tau=A.act(A.inv(H),A.sub(target,A.times(2,T)))
    hits=[i for i,(_,u) in enumerate(ch) if u==tau]
    need(len(hits)==1,'missing or ambiguous inferred child')
    z[omitted]=hits[0]
    return tuple(z[:depth]),tuple(z[depth:]),tau
def main():
    OUT.mkdir(exist_ok=True,parents=True);start=time.perf_counter()
    obs=json.loads((E/'address-variation'/'address-guards.json').read_text())
    prior=json.loads((E/'address-template-classification'/'templates.json').read_text())
    F=grammar();need(len(F)==5393,'grammar count')
    result=[];selected=[];attempts=[];oldmatches=0;depths=Counter();olddepths=Counter()
    for key in KEYS:
        o=obs[key];s=tuple(o['state']);v=tuple(o['outer_v']);need(o['active_slots']==list(range(12)),'key domain')
        data={m:[] for m in (2,3)};weight_masks={m:{} for m in (2,3)}
        for k,p in enumerate(DOMAIN):
            fr=X.table(p);ch=A.children(fr,4);q=X.obligation(fr,s,v)
            for m in (2,3):
                rows=[a+b for a,b in X.witnesses(ch,m)[q]]
                data[m].append(rows)
                for row in rows:
                    weight=tuple(-1 if i==0 else sum(VERTS[i-1]) for i in row)
                    weight_masks[m][weight]=weight_masks[m].get(weight,0)|(1<<k)
        # A single unbranched formula of THIS grammar is refuted by exact CSP.
        projections={(m,j):project(data[m],j) for m in (2,3) for j in (m-1,2*m-1)}
        for (m,j),rows in projections.items():
            ans,nodes=solve(rows,range(12),F);need(ans is None,'unbranched formula unexpectedly exists')
            attempts.append({'key':key,'axis':None,'value':None,'depth':m,'omitted':j,'solution':False,'nodes':nodes})
        candidates=[]
        for axis in range(4):
            branches=[]
            for val in range(4):
                slots=[i for i,p in enumerate(DOMAIN) if p[axis]==val];need(len(slots)==3,'coset size')
                opts=[]
                for (m,j),rows in projections.items():
                    ans,nodes=solve(rows,slots,F)
                    attempts.append({'key':key,'axis':axis,'value':val,'depth':m,'omitted':j,'solution':ans is not None,'nodes':nodes,'cost':None if ans is None else ans[0]})
                    if ans is not None:opts.append((ans[0],m,j,ans[1]))
                branches.append(min(opts) if opts else None)
            if all(b is not None for b in branches):candidates.append((sum(b[0] for b in branches),axis,branches))
        need(candidates,'no complete four-branch recipe')
        c,axis,branches=min(candidates)
        spec={'key':key,'state':s,'outer_v':v,'axis':axis,'formula_cost':c,'branches':[],'weight_signature_max':{str(m):max(x.bit_count() for x in weight_masks[m].values()) for m in (2,3)}}
        for val,(score,m,j,digits) in enumerate(branches):
            slots=[k for k,p in enumerate(DOMAIN) if p[axis]==val]
            spec['branches'].append({'value':val,'depth':m,'omitted':j,'digits':digits,'slots':slots,'cost':score})
            for k in slots:
                p=DOMAIN[k];fr=X.table(p);ch=A.children(fr,4);out=tuple(digit(f,p) for f in digits)
                L,R,tau=infer(ch,m,j,out)
                hl,tl=X.address_pose(ch,L);hr,tr=X.address_pose(ch,R);q=X.obligation(fr,s,v)
                need(tl==tr and A.relative((hl,tl),(hr,tr))==q and sum(x<0 for x in q[0])==1,'selected formula fails')
                matching=[r['witness_index'] for r in prior if r['obligation_index']==key and r['depth']==m and tuple(r['left'])==L and tuple(r['right'])==R]
                oldmatches+=bool(matching);depths[m]+=1
                old=next(r for r in prior if r['obligation_index']==key and k in r['covered_slots']);olddepths[old['depth']]+=1
                selected.append({'key':key,'slot':k,'p':p,'axis':axis,'value':val,'left':L,'right':R,'depth':m,'inferred_tau':tau,
                    'anchor':tl,'left_frame':hl,'right_frame':hr,'required_pose':q,'old_record':old['witness_index'],'matched_any_old_pair':matching})
        result.append(spec);print('KEY',key,'axis',axis,'cost',c,'branch depths',[b['depth'] for b in spec['branches']],flush=True)
    need(len(selected)==36 and len({(r['key'],r['slot']) for r in selected})==36,'coverage')
    (OUT/'recipes.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    (OUT/'selected-witnesses.json').write_text(json.dumps(selected,sort_keys=True,indent=2)+'\n')
    (OUT/'synthesis-attempts.json').write_text(json.dumps(attempts,sort_keys=True,indent=2)+'\n')
    summary={'grammar_signatures':len(F),'keys':list(KEYS),'branches':12,'obligations':36,'old_guarded_records':25,'selected_exact_old_pair_count':oldmatches,
      'new_depth_counts':dict(depths),'old_depth_counts':dict(olddepths),'unbranched_tests':12,'unbranched_solutions':0,'new_candidate_tables':0,'time_seconds':round(time.perf_counter()-start,3)}
    (OUT/'summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
    print('PASS',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
