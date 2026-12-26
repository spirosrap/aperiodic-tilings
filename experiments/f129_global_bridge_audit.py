#!/usr/bin/env python3
"""Independent, bounded geometry audit of F129's U/Pr bridge.
Input: the frame table and F129.json emitted by registered-v2 atlas.
Uses doubled CELL CENTRES; no imported atlas/cover/solver code or liveness tags.
Does not enumerate the full parent atlas, so full C1 remains a separate premise.
"""
import argparse
from functools import lru_cache
from itertools import product
from collections import Counter
import json

N = 4
I = (1, 2, 3, 4)
Z = (0,)*N
IDENT = (I, Z)
BODY = frozenset(product((1, 3), repeat=N)) - {(3,)*N}
DIR = [tuple(2*s if i==j else 0 for i in range(N))
       for j in range(N) for s in (-1,1)]

def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def scale(k,a): return tuple(k*x for x in a)
def apply(g,x): return tuple((1 if a>0 else -1)*x[abs(a)-1] for a in g)
def compose(p,q): return (apply(p[0],q[0]), plus(p[1],apply(p[0],q[1])))
def inverse(p):
    g,t=p
    h=[0]*N
    for i,a in enumerate(g): h[abs(a)-1]=(i+1)*(1 if a>0 else -1)
    h=tuple(h)
    return h,neg(apply(h,t))
def relative(p,q): return compose(inverse(p),q)
def proper(g):
    return (sum(a<0 for a in g)+sum(abs(a)>abs(b) for i,a in enumerate(g) for b in g[i+1:]))%2==0
@lru_cache(None)
def cells(p):
    g,t=p
    return frozenset(plus(apply(g,x),scale(2,t)) for x in BODY)
@lru_cache(None)
def boundary(p):
    b=cells(p)
    return frozenset(plus(x,d) for x in b for d in DIR)-b

def mask(indices): return sum(1<<j for j in set(indices))

def run(frame_path,atlas_path):
    table=json.load(open(frame_path))
    atlas=json.load(open(atlas_path))
    assert table['center']==table['0000']=='0123'
    children=[(I,(1,)*N)]
    for v in product((0,1),repeat=N):
        if all(v): continue
        g=tuple((1-2*b)*(int(a)+1) for b,a in zip(v,table[''.join(map(str,v))]))
        children.append((g,scale(4,v)))
    assert len(children)==16 and all(proper(p[0]) for p in children)
    support=set().union(*(cells(p) for p in children))
    box={tuple(2*x+1 for x in a) for a in product(range(4),repeat=N)
         if not all(x>=2 for x in a)}
    assert support==box and sum(len(cells(p)) for p in children)==len(box)==240
    lang=tuple(sorted((tuple(g),tuple(t)) for g,t in atlas['closure'][-1]['poses']))
    allowed=set(lang)
    assert len(lang)==len(allowed)==129
    def legal(p,q):
        if p==q: return True
        if cells(p)&cells(q): return False
        if not boundary(p)&cells(q): return True
        return relative(p,q) in allowed
    assert all(proper(g) and inverse(p) in allowed and not cells(p)&BODY
               and boundary(IDENT)&cells(p) for p in lang for g,t in [p])
    assert all(legal(p,q) for p in children for q in children)
    # Check the easy C1 direction D(delta p) subset P* directly,
    # but do not claim completeness of the converse atlas scan.
    checked_interfaces=0
    for g,t in lang:
        right=[compose((g,scale(2,t)),q) for q in children]
        assert not support & set().union(*(cells(q) for q in right))
        count=0
        for a in children:
            for b in right:
                if boundary(a)&cells(b):
                    assert legal(a,b)
                    count+=1
        assert count
        checked_interfaces+=count
    # All exposed neighbour cells must have one owner; requiring each distinct
    # cell is equivalent to covering each exposed panel, even at the notch.
    skin=sorted(boundary(IDENT)); assert len(skin)==61
    faces=sum(plus(x,d) not in BODY for x in BODY for d in DIR)
    assert faces==64
    hits=[mask(i for i,x in enumerate(skin) if x in cells(p)) for p in lang]
    supply=[[i for i,h in enumerate(hits) if h>>k&1] for k in range(len(skin))]
    order=sorted(range(len(skin)),key=lambda k:(len(supply[k]),k))
    agree=[mask(j for j,q in enumerate(lang) if j!=i and legal(p,q)) for i,p in enumerate(lang)]
    assert all(hits) and all(supply)
    covers=[]
    def enumerate_covers(missing,avail,chosen):
        if not missing:
            covers.append(tuple(sorted(chosen)));return
        k=next(i for i in order if missing>>i&1)
        for i in supply[k]:
            if avail>>i&1:
                assert hits[i]&missing==hits[i]
                enumerate_covers(missing^hits[i],avail&agree[i],chosen+[i])
    enumerate_covers((1<<len(skin))-1,(1<<len(lang))-1,[])
    assert len(covers)==len(set(covers))==37864
    # For each distinguished role i, the parent position and all its children
    # are fixed, even if not yet known to be present in a legal tiling.
    families=[tuple(relative(p,q) for q in children) for p in children]
    assert all(f[i]==IDENT for i,f in enumerate(families))
    assert len(set(families))==16
    role_masks=[mask(i for i,f in enumerate(families) if all(legal(p,q) for q in f)) for p in lang]
    unique=[]; hist=Counter()
    for e in covers:
        r=(1<<16)-1
        for j in e: r &= role_masks[j]
        hist[bin(r).count("1")]+=1
        assert bin(r).count("1")==1
        unique.append(r.bit_length()-1)
    # Parent centre shares a panel with every outer child, and the parent
    # central child meets all 15 outer children (possibly several panels).
    assert all(boundary(IDENT)&cells(f[0]) for i,f in enumerate(families) if i)
    assert all(boundary(IDENT)&cells(q) for q in families[0][1:])
    # Precompute all possible *actual* enclosures of the required centre,
    # including the distinguished tile itself. No test of joint global
    # extendibility, no liveness labels, no reduction to selected E' witnesses.
    options={}
    for i in range(1,16):
        center=families[i][0]
        reverse=inverse(center); idx=lang.index(reverse)
        opt=[]
        for e2 in covers:
            if idx not in e2: continue
            patch={center}|{compose(center,lang[j]) for j in e2}
            assert IDENT in patch
            can=mask(j for j,p in enumerate(lang) if all(legal(p,q) for q in patch))
            opt.append((patch,can))
        options[i]=opt
    result=Counter()
    missing_control=None; broken_cover=False
    for e,i in zip(covers,unique):
        present={IDENT}|{lang[j] for j in e}; fam=set(families[i])
        if not broken_cover:
            z=next(iter(e))
            assert set(skin)-set().union(*(cells(lang[j]) for j in e if j!=z))
            broken_cover=True
        if i==0:
            assert fam<=present
            result['center_role']+=1
            o=[(present,(1<<len(lang))-1)]
        else:
            center=families[i][0]
            assert center in present
            E=mask(e)
            o=[(a,b) for a,b in options[i] if not E&~b]
        result['no_compatible_center']+=not o
        for patch,_ in o:
            result['compatible_pairs']+=1
            result['child_checks']+=16
            missing=fam-present
            result['restored']+=len(missing)
            assert fam<=present|patch
            if missing and missing_control is None:
                q=next(iter(missing))
                assert not fam<=present|(patch-{q})
                assert q in patch
                missing_control={'role':i,'missing_child':q,'first_cover_size':len(e)}
    assert result['compatible_pairs']==9016 and result['no_compatible_center']==28848
    assert result['child_checks']==144256 and result['restored']==92554
    assert missing_control and broken_cover
    # Distinct mark, same occupied cells: it is not an identical tile.
    rem=( (2,3,1,4),Z)
    assert proper(rem[0]) and cells(rem)==BODY and not legal(IDENT,rem)
    print(json.dumps({'model':'F129 marked registered, direct doubled cell centres',
        'children':len(children),'unit_cells_in_supertiling':len(box),
        'C1_forward_contacts_checked':checked_interfaces,
        'panel_count':faces,'distinct_exterior_cells':len(skin),
        'first_covers':len(covers),'parent_count_histogram':hist,
        'central_enclosures_by_outer_role':{i:len(v) for i,v in options.items()},
        'center_and_presence':dict(result),
        'controls':{'delete_first_neighbor_rejected':broken_cover,
        'same_support_wrong_frame_rejected':True,
        'remove_required_child_from_union':missing_control}},
        indent=2,sort_keys=True))
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('frame_table');p.add_argument('atlas_output')
    a=p.parse_args();run(a.frame_table,a.atlas_output)
