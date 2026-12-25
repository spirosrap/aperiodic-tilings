"""Exact diagonal closure by admitted-child-pair-driven rule discovery.

Unlike enumerating every parent template per candidate, derive a parent
from an admitted child relative contact and a pair of reference children.
Every touching, pairwise-admissible parent has at least one such pair. No
pruning by cyclic symmetry, thresholds, or time limits.
"""
import audit_cyclic_independent as A
from collections import defaultdict
from itertools import product

def need(c,m):
    if not c:raise ValueError(m)

def direct_templates():
    n=4;owner=A.base_geometry(n);halo=defaultdict(set)
    for a,i in owner.items():
        for d in A.directions(n):
            h=A.add(a,d)
            if h not in owner:halo[h].add(i)
    result={}
    for signs in product((1,-1),repeat=4):
        g=tuple((i+1)*s for i,s in enumerate(signs))
        if A.det(g)!=1:continue
        b={A.cell_transform(g,(0,)*n,c):j for c,j in owner.items()}
        overlap={A.sub(x,y) for x in owner for y in b}
        contact=defaultdict(set)
        for h,ii in halo.items():
            for y,j in b.items():
                t=A.sub(h,y)
                if t not in overlap:contact[t].update((i,j) for i in ii)
        for t,pairs in contact.items():result[g,t]=tuple(sorted(pairs))
    need(len(result)==21646,'unexpected complete diagonal geometric template count')
    return result

def exact_diagonal(ch,P0,templates):
    """Return (short parent-pose chain or None, final language size).

    The worklist discovers every possible parent once any of its required
    contacts enters the language. Missing dependencies subscribe to future
    contact additions. Inverses are added because P is ordered/symmetric.
    """
    P=set(P0)
    need(all(A.revert(p) in P for p in P),'initial language not inverse closed')
    incoming=list(sorted(P))
    # Each relative frame r for pair i,j under diagonal parent G gives
    # a formula T = t_i + h_i u - G t_j. Precompute the constant.
    gs=sorted({g for g,t in templates})
    byrot=defaultdict(list);relinfo={}
    for G in gs:
        for i,(ha,ta) in enumerate(ch):
            ia=A.inv(ha)
            for j,(hb,tb) in enumerate(ch):
                r=A.mul(ia,A.mul(G,hb));b=A.sub(ta,A.act(G,tb))
                byrot[r].append((i,G,b))
                relinfo[G,i,j]=(r,ia,A.act(ia,A.neg(b)))
    seen=set();waiting=defaultdict(list);rules=[];ready=[]
    history=[];source={}
    def add_pose(p,origin):
        if p in P:return
        P.add(p);incoming.append(p);source[p]=origin
        for j in waiting.pop(p,()):
            rules[j][3]-=1
            if rules[j][3]==0:ready.append(j)
    def register(g,t):
        q=(g,t)
        if q in seen:return
        pairs=templates.get(q)
        if pairs is None:return
        seen.add(q)
        target=None if any(x%2 for x in t) else (g,tuple(x//2 for x in t))
        if target is not None and target in P:return
        R=set()
        for i,j in pairs:
            r,ia,b=relinfo[g,i,j]
            p=(r,A.add(A.act(ia,t),b))
            R.add(p)
        # P is symmetric, so the reverse contacts are equivalent prerequisites.
        missing=R-P;idx=len(rules)
        rules.append([q,target,R,len(missing)])
        if not missing:ready.append(idx)
        for p in missing:waiting[p].append(idx)
    def extract(rule):
        needed=set()
        def visit(idx):
            if idx in needed:return
            needed.add(idx)
            for p in rules[idx][2]:
                if p not in P0:visit(source[p])
        # The final rule is not in history; recurse through its antecedents.
        for p in rules[rule][2]:
            if p not in P0:visit(source[p])
        chain=[rules[i][0] for i in history if i in needed]+[rules[rule][0]]
        explicit=A.lift_chain(ch,4,chain)
        need(A.verify_chain(4,ch,P0,explicit),'independent replay rejected generated chain')
        return chain,len(P)
    ip=rp=0
    while ip<len(incoming) or rp<len(ready):
        # Prefer ready rules, so a contradiction can end before every
        # candidate in a large pending language has been discovered.
        while rp<len(ready):
            idx=ready[rp];rp+=1
            q,target,R,missing=rules[idx]
            need(missing==0 and R<=P,'counter invariant failed')
            if target is None:return extract(idx)
            if target in P:continue
            history.append(idx);add_pose(target,idx);add_pose(A.revert(target),idx)
        if ip<len(incoming):
            r,u=incoming[ip];ip+=1
            hu=[A.act(h,u) for h,t in ch]
            for i,G,b in byrot[r]:register(G,A.add(b,hu[i]))
    return None,len(P)

def replay_compact(ch,P0,chain):
    return A.verify_chain(4,ch,P0,A.lift_chain(ch,4,chain))
