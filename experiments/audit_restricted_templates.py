"""Independent exact geometric enumeration of the 32 signed-cyclic frames.
For each rotation, every overlap translation is a-b; every face contact
translation is h-b for a halo cell h adjacent to reference cell a. Direct
integer differences enumerate ALL such translations without bitsets or
translation bounds. Compare every contacting child pair with the generator.
"""
import audit_cyclic_independent as A
import diagonal_closure_filter as D
import collections,time

def explicit_templates(g):
    owner=A.base_geometry(4)
    b={A.cell_transform(g,(0,)*4,c):i for c,i in owner.items()}
    # Differences of occupied cells characterize exactly nonempty intersection.
    overlap={A.sub(x,y) for x in owner for y in b}
    halo=collections.defaultdict(set)
    for a,i in owner.items():
        for d in A.directions(4):
            h=A.add(a,d)
            if h not in owner:halo[h].add(i)
    contacts=collections.defaultdict(set)
    for h,ii in halo.items():
        for y,j in b.items():
            t=A.sub(h,y)
            if t not in overlap:contacts[t].update((i,j) for i in ii)
    return {t:tuple(sorted(pairs)) for t,pairs in contacts.items()}
def main():
    from itertools import product
    start=time.perf_counter()
    counts=collections.Counter()
    for k in range(4):
        p=tuple((i+k)%4 for i in range(4))
        for s in product((1,-1),repeat=4):
            g=(p,s)
            if D.det(g)!=1:continue
            sg=tuple((i+1)*q for i,q in zip(p,s))
            exact=explicit_templates(sg)
            fast={t:tuple(sorted(pairs)) for _,t,pairs in D.gen(g)}
            if exact!=fast:raise ValueError(('template discrepancy',g,len(exact),len(fast)))
            counts['cyclic']+=len(exact)
            if k==0:counts['diagonal']+=len(exact)
            print('PASS rotation',g,'templates',len(exact),flush=True)
    if counts!={'diagonal':21646,'cyclic':86652}:raise ValueError(counts)
    print('PASS all 32 rotations; exact template equality',dict(counts),'seconds',round(time.perf_counter()-start,3),flush=True)
if __name__=='__main__':main()
