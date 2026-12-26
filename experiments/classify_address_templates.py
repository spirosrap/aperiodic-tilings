"""Symbolic word/anchor classification of exactly the 80 saved address pairs.
Only evaluates the same twelve declared permutation values, no address search."""
import itertools,json,hashlib
from collections import Counter,defaultdict
from pathlib import Path
import audit_cyclic_independent as A
import address_variation_witnesses as X
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'address-template-classification'
I=A.eye(4);Z=A.zeros(4);DOMAIN=X.DOMAIN;ALL=(1<<len(DOMAIN))-1
VERTS=('central',*A.S(4));BASE=X.table(X.BASE)
VAR={A.move(tuple((i+k)%4 for i in range(4)),(0,0,1,1)):k for k in range(4)}
def need(x,m):
    if not x:raise ValueError(m)
def word(*words):
    # Constants are signed permutation matrices; integer tokens ±1 mean X±1.
    out=[]
    for q in (v for w in words for v in w):
        if isinstance(q,tuple):
            if q==I:continue
            if out and isinstance(out[-1],tuple):
                q=A.mul(out.pop(),q)
                if q==I:continue
            out.append(q)
        elif out and isinstance(out[-1],int) and out[-1]==-q:out.pop()
        else:out.append(q)
    return tuple(out)
def inverse(w):return word(tuple(A.inv(v) if isinstance(v,tuple) else -v for v in reversed(w)))
def frame(v):
    if v=='central':return ()
    if v in VAR:
        k=VAR[v];C=tuple((i-k)%4+1 for i in range(4))
        return word((C,),(1,),(A.inv(C),))
    return word((tuple(i+1 for i in BASE[v]),))
def child(v):
    if v=='central':return ()
    return word((tuple(-i-1 if x else i+1 for i,x in enumerate(v)),),frame(v))
def term(w,v):
    # Any final known matrix acts on the vector. X fixes constant vectors.
    while w:
        q=w[-1]
        if isinstance(q,tuple):v=A.act(q,v);w=w[:-1]
        elif len(set(v))==1:w=w[:-1]
        else:break
    return w,v
def expr(terms):
    d={}
    for w,v in terms:
        w,v=term(w,v);d[w]=A.add(d.get(w,Z),v)
    return {w:v for w,v in d.items() if v!=Z}
def address(a):
    H=();terms=[]
    for l,i in enumerate(a):
        v=VERTS[i];t=(1,)*4 if i==0 else tuple(4*x for x in v)
        terms.append((H,A.times(2**(len(a)-l-1),t)));H=word(H,child(v))
    return H,expr(terms)
def difference(lt,rt):return expr(list(lt.items())+[(w,A.neg(v)) for w,v in rt.items()])
def target(s,v):
    a,b=s;w=tuple(1-x if i==a else x for i,x in enumerate(v))
    return word(inverse(frame(v)),(tuple(-i-1 if i==b else i+1 for i in range(4)),),frame(w))
def evalword(w,p):
    m=tuple(i+1 for i in p);r=I
    for t in w:r=A.mul(r,t if isinstance(t,tuple) else m if t==1 else A.inv(m))
    return r
def evalexpr(e,p):
    r=Z
    for w,v in e.items():r=A.add(r,A.act(evalword(w,p),v))
    return r
def exprjson(e):return [[w,v] for w,v in sorted(e.items(),key=lambda kv:repr(kv[0]))]
def mask(vals):return sum(1<<v for v in vals)
def slots(m):return [i for i in range(len(DOMAIN)) if m>>i&1]
def atom_mask(a):
    i,op,j=a
    return mask(k for k,p in enumerate(DOMAIN) if (p[i]==j)==(op=='='))
LITS=tuple((i,op,j) for i in range(4) for op in ('=','!=') for j in range(4))
TERMS=[((),ALL)]+[((a,),atom_mask(a)) for a in LITS]+[(t,atom_mask(t[0])&atom_mask(t[1])) for t in itertools.combinations(LITS,2)]
def dnf(goal,domain):
    # Minimize total literals, then number of terms, among DNF with each
    # conjunction of at most two coordinate literals. Exact on domain only.
    goal&=domain
    if goal==domain:return ((),)
    best={}
    for term,m in TERMS:
        v=m&domain
        if v and not v&~goal:
            if v not in best or (len(term),term)<(len(best[v]),best[v]):best[v]=term
    cost={0:(0,0,())}
    for have in sorted(range(1<<12),key=int.bit_count):
        if have not in cost:continue
        c,n,t=cost[have]
        for v,q in best.items():
            new=have|v
            if new==have:continue
            option=(c+len(q),n+1,tuple(sorted((*t,q))))
            if new not in cost or option<cost[new]:cost[new]=option
    need(goal in cost,'DNF unavailable')
    return cost[goal][2]
def dnf_mask(d):
    x=0
    for term in d:
        m=ALL
        for a in term:m &= atom_mask(a)
        x|=m
    return x
def word_type(w):
    t=tuple(x for x in w if isinstance(x,int))
    if not t:return 'identity'
    if len(t)==1:return 'assignment'
    if len(t)==2:return 'conjugacy' if t[0]!=t[1] else 'twisted_square'
    return str(len(t))+'_factor_word'
def main():
    OUT.mkdir(exist_ok=True,parents=True)
    source=E/'address-variation'/'address-guards.json'
    obs=json.loads(source.read_text());rows=[];plans=[];counts=Counter();instances=Counter();wordcounts=Counter();pattern_keys=defaultdict(set)
    for i,o in enumerate(obs):
        s=tuple(o['state']);v=tuple(o['outer_v']);g=target(s,v);active=mask(o['active_slots']);covered=0;reusable=[]
        for j,z in enumerate(o['witnesses']):
            L,l=address(z['left']);R,r=address(z['right']);d=difference(l,r);w=word(inverse(L),R,inverse(g))
            am=mask(k for k,p in enumerate(DOMAIN) if evalexpr(d,p)==Z)
            rm=mask(k for k,p in enumerate(DOMAIN) if evalword(w,p)==I)
            valid=am&rm;need(slots(valid&active)==z['guard_slots'],'saved guard mismatch')
            need(rm&~am==0,'rotation does not imply anchor')
            # Independently cross-check symbolic words with previously used numeric address formula on all slots.
            for k,p in enumerate(DOMAIN):
                fr=X.table(p);ch=A.children(fr,4)
                lh,la=X.address_pose(ch,z['left']);rh,ra=X.address_pose(ch,z['right'])
                need(evalword(L,p)==lh and evalword(R,p)==rh and evalexpr(l,p)==la and evalexpr(r,p)==ra and evalword(g,p)==X.obligation(fr,s,v)[0],'symbolic evaluation')
            positions=[(name,k) for name in ('left','right') for k,c in enumerate(z[name]) if VERTS[c] in VAR]
            if not d and not w:
                need(all(not q for q in (*l.keys(),*r.keys())),'anchor not fixed')
                kind='constant_identity' if not positions else 'final_factor_identity'
                need(all(k==len(z[name])-1 for name,k in positions),'unexpected variable prefix uniform')
            elif not d:
                kind='fixed_anchor_frame_guard';need(all(not q for q in (*l.keys(),*r.keys())),'anchor not fixed')
            else:kind='anchor_frame_guard'
            full=dnf(valid,ALL);local=dnf(valid,active)
            need(dnf_mask(full)==valid and (dnf_mask(local)&active)==(valid&active),'DNF mask')
            assigned=mask(z['covered_slots']);need(not covered&assigned and assigned<=ALL and assigned&~valid==0,'assigned cover')
            covered|=assigned;counts[kind]+=1;instances[kind]+=len(z['covered_slots']);wordcounts[word_type(w)]+=1;pattern_keys[kind].add(i)
            row={'obligation_index':i,'witness_index':j,'state':s,'outer_v':v,'depth':z['depth'],'left':z['left'],'right':z['right'],
                 'pattern':kind,'variable_positions':positions,'left_frame_word':L,'right_frame_word':R,'required_frame_word':g,
                 'left_anchor':exprjson(l),'right_anchor':exprjson(r),'anchor_residual':exprjson(d),'rotation_residual':w,
                 'rotation_word_type':word_type(w),'anchor_slots':slots(am),'rotation_slots':slots(rm),'valid_slots':slots(valid),
                 'full_DNF':full,'active_DNF':local,'active_slots':o['active_slots'],'guard_slots':z['guard_slots'],'covered_slots':z['covered_slots']}
            rows.append(row);reusable.append({'witness_index':j,'active_DNF':local,'covers':z['covered_slots']})
        need(covered==active,'complete original cover')
        # Simplified disjunction: same witnesses selected, guards exact on active domain.
        need((mask(k for k in range(12) if any(dnf_mask(r['active_DNF'])>>k&1 for r in reusable))&active)==active,'simplified cover missing')
        private=[]
        for j,z in enumerate(o['witnesses']):
            other=set().union(*(set(w['guard_slots']) for k,w in enumerate(o['witnesses']) if k!=j))
            own=sorted(set(z['guard_slots'])-other);need(own,'redundant selected witness')
            private.append({'witness_index':j,'private_slots':own})
        plans.append({'obligation_index':i,'state':s,'outer_v':v,'active_slots':o['active_slots'],'alternatives':reusable,
                      'covered_slots':slots(covered),'multi_witness':len(reusable)>1,'private_slots':private})
    need(len(rows)==80 and sum(instances.values())==292,'fixed scope')
    (OUT/'templates.json').write_text(json.dumps(rows,sort_keys=True,indent=2)+'\n')
    (OUT/'simplified-cover.json').write_text(json.dumps(plans,sort_keys=True,indent=2)+'\n')
    guarded=[r for r in rows if r['rotation_residual']]
    def literal_count(d):return sum(len(t) for t in d)
    summary={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'records':len(rows),'distinct_address_pairs':len({(r['depth'],tuple(r['left']),tuple(r['right'])) for r in rows}),
        'obligation_keys':len(obs),'active_instances':sum(instances.values()),'pattern_pairs':dict(counts),'pattern_instances':dict(instances),
        'pattern_obligation_keys':{k:len(v) for k,v in pattern_keys.items()},
        'rotation_word_types':dict(wordcounts),'conditional_pairs':len(guarded),'irredundant_within_saved_cover':sum(len(p['private_slots']) for p in plans),'conditional_full_literal_counts':dict(Counter(literal_count(r['full_DNF']) for r in guarded)),
        'conditional_active_literal_counts':dict(Counter(literal_count(r['active_DNF']) for r in guarded)),
        'conditional_full_slot_counts':dict(Counter(len(r['valid_slots']) for r in guarded)),
        'all_rotation_guards_imply_anchor_on_domain':True,'multi_witness_obligation_keys':sum(p['multi_witness'] for p in plans),'new_tables':0}
    (OUT/'summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
    print('PASS classification',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
