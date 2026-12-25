#!/usr/bin/env python3
"""Independent finite audit: no chairN, cert3, cert6 or project filter imports.

Internal coordinates: ordinary unit-cell lower corners, signed 1-based axis
indices for the row of each rotation; exact integer translations of points.
Uses direct cell-owner geometry (not the earlier bitset templates).
"""
from itertools import product,permutations
from collections import defaultdict,Counter,deque
from functools import lru_cache
from pathlib import Path
import json, time, multiprocessing as mp, argparse, hashlib
ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidence'
def check(test,msg):
    if not test: raise ValueError(msg)
def freeze(v):return tuple(freeze(x) for x in v) if isinstance(v,list) else v
def neg(v):return tuple(-x for x in v)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return add(a,neg(b))
def times(k,a):return tuple(k*x for x in a)
def sgn(a):return 1 if a>0 else -1
def act(g,v):return tuple(sgn(a)*v[abs(a)-1] for a in g)
def mul(g,h):return tuple(sgn(a)*h[abs(a)-1] for a in g)
def inv(g):
    r=[0]*len(g)
    for i,a in enumerate(g):r[abs(a)-1]=sgn(a)*(i+1)
    return tuple(r)
def parity(p):return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
def det(g):return parity(tuple(abs(a) for a in g))*(-1)**sum(a<0 for a in g)
def pose(g,t):return (g,t)
def relative(a,b):
    i=inv(a[0]);return mul(i,b[0]),act(i,sub(b[1],a[1]))
def revert(p):
    i=inv(p[0]);return i,act(i,neg(p[1]))
def unpose(p):return tuple((i+1)*s for i,s in zip(p[0][0],p[0][1])),tuple(p[1])
def read_jsonl(p):return [json.loads(l) for l in p.read_text().splitlines() if l]
def S(n):return tuple(v for v in product((0,1),repeat=n) if not all(v))
def eye(n):return tuple(range(1,n+1))
def zeros(n):return (0,)*n
def children(fr,n):
    return ((tuple(i+1 for i in fr['0']),(1,)*n),)+tuple(
        (tuple((i+1)*(-1 if v[j] else 1) for j,i in enumerate(fr[v])),times(4,v))
        for v in S(n))
@lru_cache(None)
def directions(n):return tuple(tuple(s if i==j else 0 for i in range(n)) for j in range(n) for s in (-1,1))
def cell_transform(g,t,c):
    # A negative signed unit interval [u,u+1] becomes [-u-1,-u].
    return tuple((c[abs(x)-1] if x>0 else -c[abs(x)-1]-1)+z for x,z in zip(g,t))
def cells(g,t,n):return {cell_transform(g,t,c) for c in S(n)}
@lru_cache(None)
def bare_children(n):
    return ((eye(n),(1,)*n),)+tuple((tuple((-1 if v[j] else 1)*(j+1) for j in range(n)),times(4,v)) for v in S(n))
def geometry(children_,n):
    owner={}
    for i,(g,t) in enumerate(children_):
        for c in cells(g,t,n):
            if c in owner:raise ValueError('overlapping child cells')
            owner[c]=i
    return owner
@lru_cache(None)
def base_geometry(n):
    owner=geometry(bare_children(n),n)
    expected={v for v in product(range(4),repeat=n) if any(x<2 for x in v)}
    check(set(owner)==expected,'incorrect partition')
    return owner
@lru_cache(None)
def inner_pairs(n):
    owner=base_geometry(n);return tuple(sorted({(i,owner[z]) for c,i in owner.items() for d in directions(n) if (z:=add(c,d)) in owner and owner[z]!=i}))
@lru_cache(maxsize=None)
def cross_pairs(n,g,t):
    a=base_geometry(n)
    b={cell_transform(g,t,c):i for c,i in a.items()}
    if a.keys() & b.keys():return None
    return tuple(sorted({(i,b[z]) for c,i in a.items() for d in directions(n) if (z:=add(c,d)) in b}))
def transformed(children_,g,t):
    return tuple((mul(g,h),add(t,act(g,u))) for h,u in children_)
def requirements(n,ch,g,t):
    pairs=cross_pairs(n,g,t)
    if not pairs:return None
    b=transformed(ch,g,t)
    p=set()
    for i,j in pairs:
        q=relative(ch[i],b[j]);p.add(q);p.add(revert(q))
    return p
def layer(n,ch,p):
    g,t=p
    r=requirements(n,ch,g,times(2,t))
    check(r is not None,'hierarchical parent must touch disjointly')
    return r
def language_levels(fr,n):
    ch=children(fr,n)
    check(all(det(g)==1 for g,t in ch),'improper child frames')
    p1={relative(ch[i],ch[j]) for i,j in inner_pairs(n)}
    P=set(p1);front=set(p1)
    yield 1,frozenset(P)
    depth=1
    while front:
        Q=set()
        for p in front:Q.update(layer(n,ch,p))
        front=Q-P;P|=front;depth+=1
        yield depth,frozenset(P)
def full_language(fr,n):
    last=None
    for _,last in language_levels(fr,n):pass
    return last
def inversion_chain(n,ch,P):
    J=neg(eye(n))
    if n%2:return None
    t=lambda j,m:tuple(0 if i==j else m for i in range(n))
    # Independently construct the actual three parent configurations.
    for j in range(n):
        a=(J,t(j,4));req=requirements(n,ch,*a)
        if not req or not req<=P:continue
        P1=P|{(J,t(j,2))}
        for k in range(n):
            b=(J,t(k,2));r=requirements(n,ch,*b)
            if not r or not r<=P1:continue
            P2=P1|{(J,t(k,1))}
            for l in range(n):
                c=(J,t(l,1));r=requirements(n,ch,*c)
                if r and r<=P2:return (a,b,c)
    return None
def verify_chain(n,ch,P,chain):
    P=set(P)
    check(len(chain)>0,'empty proof')
    for i,(g,t,pairs) in enumerate(chain):
        check(det(g)==1,'improper parent')
        actual=cross_pairs(n,g,t)
        check(actual and tuple(sorted(pairs))==actual,'parent geometry or touching pairs differ')
        need=requirements(n,ch,g,t)
        check(need<=P,'antecedent absent')
        odd=any(x%2 for x in t)
        if i==len(chain)-1:
            check(odd,'last pose not offset')
        else:
            check(not odd,'premature offset')
            q=(g,tuple(x//2 for x in t))
            P.add(q);P.add(revert(q))
    return True
def lift_chain(ch,n,chain):
    return tuple((g,t,cross_pairs(n,g,t)) for g,t in chain)
# Independently enumerate cyclic-equivariant tables. Use standard function
# permutations for conjugation, distinct from our signed row representation.
def perm_mul(a,b):return tuple(a[b[i]] for i in range(len(a)))
def perm_inv(a):return tuple(a.index(i) for i in range(len(a)))
def conjugate(g,p):return perm_mul(perm_mul(g,p),perm_inv(g))
def move(g,v):return tuple(v[g.index(i)] for i in range(len(g)))
def equivariant_choices(group,n=4):
    U=S(n); ps=list(permutations(range(n)));seen=set();data=[]
    for v in U:
        if v in seen:continue
        orb=sorted({move(g,v) for g in group});seen.update(orb)
        stab=[g for g in group if move(g,v)==v]
        opts=[p for p in ps if parity(p)==(-1)**sum(v) and all(conjugate(g,p)==p for g in stab)]
        data.append((v,orb,opts))
    return data
def build_table(group,data,choice,n=4):
    fr={'0':tuple(range(n))}
    for (v,orb,_),p in zip(data,choice):
        for g in group:
            w=move(g,v);q=conjugate(g,p)
            check(w not in fr or fr[w]==q,'inconsistent stabilizer')
            fr[w]=q
    return fr
def table_key(fr):return tuple(fr[k] for k in ['0',*S(4)])
def read_artifacts():
    branches={}
    for branch,folder,files in [('identity','diagonal-study',[('diagonal-study','short-certificates.jsonl'),('cyclic-study','short-certificates.jsonl')]),('halfturn','halfturn-study',[('halfturn-study','short-certificates.jsonl')])]:
        rows=read_jsonl(E/folder/'z4-survivors.jsonl')
        table={}
        for r in rows:
            fr={freeze(k):freeze(v) for k,v in r['frames']};key=table_key(fr)
            check(key not in table,'duplicate hard table')
            table[key]={'index':r['index'],'P0':frozenset(unpose(p) for p in r['P0'])}
        for f,name in files:
            for c in read_jsonl(E/f/name):
                fr={freeze(k):freeze(v) for k,v in c['frames']};key=table_key(fr)
                check(key in table and table[key]['index']==c['index'] and 'chain' not in table[key],'certificate indexing or duplicate')
                table[key]['chain']=tuple((unpose((g,t))[0],tuple(t),tuple(map(tuple,pairs))) for g,t,pairs in c['chain'])
                table[key]['stage']=c.get('stage','diagonal' if f=='diagonal-study' else 'cyclic')
        check(all('chain' in r for r in table.values()),'missing hard certificate')
        branches[branch]=table
    return branches
HARD=None
def initializer():
    global HARD
    HARD=read_artifacts()
def audit_one(item):
    branch,fr=item;n=4;ch=children(fr,n);key=table_key(fr)
    # For every candidate validate its actual child partition on two
    # representative geometries; all unsigned permutations preserve C.
    P=None;d=None
    for d,P in language_levels(fr,n):
        if d>=2:
            witness=inversion_chain(n,ch,P)
            if witness:
                stage=str(d) if d<=3 else 'fixedpoint'
                check(key not in HARD[branch],'stored survivor fails earlier')
                verify_chain(n,ch,P,lift_chain(ch,n,witness))
                return branch,stage,None
    check(key in HARD[branch],'hard table missing from artifacts')
    row=HARD[branch][key];check(P==row['P0'],'independent P0 mismatch')
    verify_chain(n,ch,P,row['chain'])
    return branch,row['stage'],key
def controls():
    # A known positive 3D construction: full coarsening equality after one
    # expansion, not merely survival of our restricted 4D filter.
    canon3={'0':(0,1,2),(0,0,0):(0,1,2),(0,0,1):(0,2,1),(0,1,0):(2,1,0),(0,1,1):(1,2,0),(1,0,0):(1,0,2),(1,0,1):(0,1,2),(1,1,0):(2,0,1)}
    n=3;ch=children(canon3,n);P=full_language(canon3,n);hist=[len(P)]
    check(geometry(ch,n)==base_geometry(n),'3D partition control')
    for _ in range(5):
        candidates=set()
        for a in ch:
            for g,t in P:
                desired_g=mul(a[0],g);desired_t=add(a[1],act(a[0],t))
                for b in ch:
                    G=mul(desired_g,inv(b[0]));T=sub(desired_t,act(G,b[1]))
                    candidates.add((G,T))
        allowed=set()
        for g,t in candidates:
            req=requirements(n,ch,g,t)
            if req and req<=P:
                check(not any(x%2 for x in t),'positive control offset')
                allowed.add((g,tuple(x//2 for x in t)))
        q=P|allowed;hist.append(len(q))
        if q==P:
            check(allowed==P,'positive control exact equality');break
        P=q
    check(hist==[30,44,44],'positive control wrong count')
    print('CONTROL independent 3D full C1 equality:',hist,flush=True)
    # A known negative construction and deliberate corruptions.
    fr={'0':(0,1,2,3),**{v:((0,1,2,3) if sum(v)%2==0 else (1,0,2,3)) for v in S(4)}}
    ch=children(fr,4);check(geometry(ch,4)==base_geometry(4),'4D partition')
    P=full_language(fr,4);w=inversion_chain(4,ch,P);check(w is not None,'negative canonical control')
    chain=lift_chain(ch,4,w);verify_chain(4,ch,P,chain)
    print('CONTROL canonical 4D explicit odd offset:',chain[-1][1],flush=True)
    # Different independent direct cell-owner construction of level-2 contacts.
    patch=[]
    for g,t in ch:patch.extend(transformed(ch,g,times(2,t)))
    owner=geometry(patch,4)
    direct={relative(patch[i],patch[owner[z]]) for c,i in owner.items() for d in directions(4) if (z:=add(c,d)) in owner and owner[z]!=i}
    p2=dict(language_levels(fr,4))[2]
    check(direct==p2,'explicit patch P2 cross-check')
    print('CONTROL explicit level-2 full patch contact set matches recurrence:',len(p2),flush=True)
    bad=[('wrong pair',chain[:-1]+((chain[-1][0],chain[-1][1],((0,0),)),),P),('missing seed',chain,frozenset()),('missing odd end',chain[:-1],P),('improper frame',chain[:-1]+(((-1,2,3,4),chain[-1][1],chain[-1][2]),),P)]
    for name,q,R in bad:
        try:verify_chain(4,ch,R,q)
        except ValueError:print('CONTROL corrupted proof rejected:',name,flush=True)
        else:raise ValueError('corrupt proof accepted: '+name)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--workers',type=int,default=6);ap.add_argument('--controls-only',action='store_true');args=ap.parse_args()
    t0=time.perf_counter();controls()
    if args.controls_only:return
    group=[tuple((i+k)%4 for i in range(4)) for k in range(4)]
    data=equivariant_choices(group)
    print('Orbit sizes / stabilizer options:',[(len(o),len(o2)) for _,o,o2 in data],flush=True)
    check([(len(o),len(o2)) for _,o,o2 in data]==[(1,2),(4,12),(4,12),(2,4),(4,12)],'orbit count')
    rows=[];keys=set();counts=Counter();hard=read_artifacts()
    for choice in product(*(x[2] for x in data)):
        fr=build_table(group,data,choice)
        check(len(fr)==16 and all(parity(fr[v])==(-1)**sum(v) for v in S(4)),'parity')
        check(all(fr[move(g,v)]==conjugate(g,fr[v]) for v in S(4) for g in group),'equivariance')
        key=table_key(fr);check(key not in keys,'duplicate enumeration');keys.add(key)
        branch='identity' if fr[(0,0,0,0)]==(0,1,2,3) else 'halfturn'
        rows.append((branch,fr));counts[branch]+=1
    check(counts=={'identity':6912,'halfturn':6912},'branch enumeration counts')
    print('Independent distinct enumeration:',dict(counts),flush=True)
    results=defaultdict(Counter);seen=defaultdict(set)
    with mp.Pool(args.workers,initializer=initializer) as pool:
        for i,(b,stage,k) in enumerate(pool.imap_unordered(audit_one,rows,chunksize=8),1):
            results[b][stage]+=1
            if k is not None:seen[b].add(k)
            if i%1000==0:print('audited',i,round(time.perf_counter()-t0,1),flush=True)
    for b in hard:check(seen[b]==hard[b].keys(),'unused or missing artifact')
    expected={'identity':{'2':5448,'3':1264,'diagonal':152,'cyclic':48},'halfturn':{'2':5448,'3':1248,'fixedpoint':20,'diagonal':148,'cyclic':48}}
    check(dict(results)==expected,'stage counts mismatch')
    print('PASS', {b:dict(c) for b,c in results.items()},'all tables:',len(keys),'hard certs:',sum(map(len,seen.values())),'seconds:',round(time.perf_counter()-t0,3),flush=True)
if __name__=='__main__':main()
