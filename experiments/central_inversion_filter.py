"""Fast sufficient C1 rejection filter (not a complete classification).
Run: PYTHONPATH=.work/upstream python3 experiments/central_inversion_filter.py
"""
import itertools, time, random
from collections import defaultdict, Counter
from chairN import Chair, identity, compose, inverse, apply, vadd, vscale, det
from cert3 import language
from cert6 import canonical_frames, perm_sign

N=4; I=identity(N); J=(tuple(range(N)),(-1,)*N); Z=(0,)*N
U=[v for v in itertools.product((0,1),repeat=N) if not all(v)]
PERMS=list(itertools.permutations(range(N)))
OPTIONS={v:[p for p in PERMS if perm_sign(p)==(-1)**sum(v)] for v in U}
INDEX={v:i+1 for i,v in enumerate(U)}
assert det(J)==1

def axis_t(j,m=1):return tuple(0 if i==j else m for i in range(N))

def zero_contacts(ch,k=2):
    """Exactly the zero-translation contacts in patch(k): equal translations
    and one differing orthant sign. These conditions are equivalent to
    panel-adjacency for the unmarked corner-deleted box at equal origins."""
    groups=defaultdict(list)
    for g,t in ch.patch(k):groups[t].append(g)
    out=set()
    for gs in groups.values():
        for a,b in itertools.combinations(gs,2):
            if sum(x!=y for x,y in zip(a[1],b[1]))==1:
                g=compose(inverse(a),b)
                out.add((g,Z));out.add((inverse(g),Z))
    return out

def required(ch,j):
    out=set()
    for v in U:
        if v[j]!=0:continue
        w=tuple(v[i] if i==j else 1-v[i] for i in range(N))
        a=ch.children[INDEX[v]][0]; b=ch.children[INDEX[w]][0]
        out.add((compose(inverse(a),compose(J,b)),Z))
    return out

def check(ch,P):
    """A seed for any axis is enough: use the permutation of axes induced
    by child 1 to select the correct two later witnesses."""
    seeds={j for j in range(4) if required(ch,j)<=P}
    if not seeds:return None
    pi=ch.children[1][0][0]
    pre={pi[j]:j for j in range(4)}
    j=min(seeds); k=pre[j]; ell=pre[k]
    return (j,k,ell)

def direct_requirements(ch,j,m):
    A=ch.children
    T=axis_t(j,m)
    B=[(compose(J,h),vadd(T,apply(J,tau))) for h,tau in A]
    X=[set(ch.cubes(a)) for a in A];Y=[set(ch.cubes(b)) for b in B]
    assert len(set.union(*X))==len(set.union(*Y))==240
    assert set.union(*X).isdisjoint(set.union(*Y))
    out=[]
    for i,x in enumerate(X):
        halo={vadd(c,d) for c in x for d in ch.dirs}-x
        for j,y in enumerate(Y):
            if not halo.isdisjoint(y):out.append((i,j,ch.rel(A[i],B[j])))
    return out

def verify_witness(ch,seed,w):
    j,k,ell=w
    r4=direct_requirements(ch,j,4)
    assert len(r4)==8 and {p for _,_,p in r4}==required(ch,j)<=seed
    assert direct_requirements(ch,k,2)==[(1,1,(J,axis_t(j,2)))]
    assert direct_requirements(ch,ell,1)==[(1,1,(J,axis_t(k)))]
    assert any(x%2 for x in axis_t(ell))

def sample(n=1000,seed=101):
    rng=random.Random(seed);stats=Counter();times=defaultdict(float); witnesses=[]
    canonical=Chair(4,canonical_frames(4))
    P=zero_contacts(canonical);w=check(canonical,P)
    assert w is not None;verify_witness(canonical,P,w)
    assert P=={p for p in canonical.contacts(canonical.patch(2)) if p[1]==Z}
    t0=time.perf_counter()
    for i in range(n):
        frames={'0':tuple(range(4)),**{v:rng.choice(OPTIONS[v]) for v in U}}
        ch=Chair(4,frames)
        t=time.perf_counter();P=zero_contacts(ch,2);w=check(ch,P);times[2]+=time.perf_counter()-t
        # Compare optimized computation to exact cell-based upstream enumeration.
        if i<30:assert P=={p for p in ch.contacts(ch.patch(2)) if p[1]==Z}
        if w is not None:
            stats['level2']+=1
            if stats['level2']<=30: verify_witness(ch,P,w)
            continue
        t=time.perf_counter();P=zero_contacts(ch,3);w=check(ch,P);times[3]+=time.perf_counter()-t
        if w is not None:
            stats['level3']+=1
            if stats['level3']<=10:
                assert P=={p for p in ch.contacts(ch.patch(3)) if p[1]==Z}
                verify_witness(ch,P,w)
            continue
        t=time.perf_counter();P,_=language(ch,verbose=False);w=check(ch,P);times['fixedpoint']+=time.perf_counter()-t
        if w is not None:
            stats['fixedpoint']+=1;verify_witness(ch,P,w)
        else:
            stats['survived']+=1
            witnesses.append(frames)
        if (i+1)%100==0: print(i+1,dict(stats),flush=True)
    print('sample',n,'seed',seed,'canonical witness',check(canonical,zero_contacts(canonical)))
    print('counts:',dict(stats),'elapsed:',round(time.perf_counter()-t0,3),'seconds')
    print('filter times:',dict(times))
    print('remaining (not proved C1-pass):',len(witnesses))
    return stats

if __name__=='__main__':sample()
