"""Independent replay using explicit finite substitution patches, actual
child occupancy and direct face adjacency. No search/closure-finder imports.
Only the 576 saved pilot records are read, never the broader family."""
import hashlib,json,time
from pathlib import Path
from collections import Counter
from itertools import permutations
import audit_cyclic_independent as A

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evidence'/'independent-singletons'
N=4
I=A.eye(N);Z=(0,)*N
PLUS=tuple(tuple(int(i==j) for i in range(N)) for j in range(N))
def need(c,m):
    if not c: raise ValueError(m)
def direct_owner(poses):
    owner={}
    for i,(g,t) in enumerate(poses):
        for c in A.S(N):
            v=tuple(t[j]+(c[abs(x)-1] if x>0 else -c[abs(x)-1]-1) for j,x in enumerate(g))
            need(v not in owner,'overlap in actual geometry')
            owner[v]=i
    return owner
def direct_rel(a,b):
    # Independently solve a(x)=b(y) using row-indexed signed permutations.
    g,t=a;h,u=b
    rows=[0]*N;shift=[0]*N
    for j,k in enumerate(g):
        q=abs(k)-1;s=1 if k>0 else -1
        rows[q]=s*h[j];shift[q]=s*(u[j]-t[j])
    return tuple(rows),tuple(shift)
def compose(a,b,scale=1):
    g,t=a;h,u=b
    return (tuple((1 if k>0 else -1)*h[abs(k)-1] for k in g),
            tuple(t[j]+scale*(1 if k>0 else -1)*u[abs(k)-1] for j,k in enumerate(g)))
def patch(ch,depth):
    # Materialize entire finite patch, then derive ordered touching contacts.
    ps=[(I,Z)]
    for level in range(depth-1,-1,-1):
        ps=[compose(a,b,2**level) for a in ps for b in ch]
    owner=direct_owner(ps)
    pairs=set()
    for v,i in owner.items():
        for d in PLUS:
            j=owner.get(tuple(x+y for x,y in zip(v,d)))
            if j is not None and i!=j:pairs.add((i,j))
    P=set()
    for i,j in pairs:
        P.add(direct_rel(ps[i],ps[j]));P.add(direct_rel(ps[j],ps[i]))
    return P
def geometry(ch,p,owner):
    b=tuple(compose(p,a) for a in ch);other=direct_owner(b)
    need(not owner.keys() & other.keys(),'parent overlap')
    witnesses={}
    for v,i in owner.items():
        for d in A.directions(N):
            w=tuple(x+y for x,y in zip(v,d));j=other.get(w)
            if j is not None:witnesses.setdefault((i,j),(v,w))
    need(witnesses,'parent has no panel contact')
    req=set()
    for i,j in witnesses:
        req.add(direct_rel(ch[i],b[j]));req.add(direct_rel(b[j],ch[i]))
    return req,[{'children':[i,j],'cell_A':v,'cell_B':w,'pose_A':ch[i],'pose_B':b[j],
                 'relative':direct_rel(ch[i],b[j])} for (i,j),(v,w) in sorted(witnesses.items())]
def replay(ch,base,chain,stage):
    owner=direct_owner(ch);P=set(base);expanded=[]
    need(chain,'empty rejection')
    for i,p in enumerate(chain):
        g,t=p
        need(sorted(map(abs,g))==[1,2,3,4] and A.det(g)==1,'improper rotation')
        if stage.startswith('inversion'):need(g==(-1,-2,-3,-4),'not inversion')
        elif stage=='diagonal':need(all(abs(x)==j+1 for j,x in enumerate(g)),'not diagonal')
        elif stage=='signed-cyclic':need(any(all(abs(x)==(j+k)%4+1 for j,x in enumerate(g)) for k in range(4)),'not cyclic')
        req,witness=geometry(ch,p,owner)
        need(req<=P,'not all actual cross-child contacts admitted')
        odd=any(x%2 for x in t)
        need(odd==(i==len(chain)-1),'incorrect terminal parity')
        expanded.append({'G':g,'T':t,'requirements':sorted(req),'touching_pairs':witness,
                         'conclusion':None if odd else (g,tuple(x//2 for x in t))})
        if not odd:
            q=(g,tuple(x//2 for x in t));P.add(q);P.add(direct_rel(q,(I,Z)))
    return expanded
def main():
    start=time.perf_counter()
    table=A.read_jsonl(OUT/'tables.jsonl');res=A.read_jsonl(OUT/'results.jsonl')
    manifest=json.loads((OUT/'manifest.json').read_text())
    need(hashlib.sha256((OUT/'tables.jsonl').read_bytes()).hexdigest()==manifest['tables_sha256'],'table digest')
    need(len(table)==len(res)==576,'pilot count')
    odd=[p for p in permutations(range(4)) if A.parity(p)==-1]
    seen=set();coverage=set();counts=Counter();rep=None
    for row,r in zip(table,res):
        fr={A.freeze(k):A.freeze(v) for k,v in row['frames']}
        key=A.table_key(fr);h=hashlib.sha256(json.dumps(key,separators=(',',':')).encode()).hexdigest()
        need(h==r['table_id']==row['table_id'] and h not in seen,'bad or duplicate table id')
        need(all(row[k]==r[k] for k in ('base_index','branch','choice_indices','membership','old_index')),'record identity')
        seen.add(h);coverage.add((row['base_index'],row['branch'],*row['choice_indices']))
        i,j=row['choice_indices'];need(fr[(1,0,0,0)]==odd[i] and fr[(0,0,1,0)]==odd[j],'choice mismatch')
        ch=A.children(fr,N);stage=r['stage']
        if stage=='inconclusive':
            counts[stage]+=1;continue # no negative proof to replay; do not count as pass
        # Independent construction: explicit 256-chair patch gives L2;
        # explicit 4096-chair patch gives L3 (all diagonal bases stabilize
        # at L2 or L3 in this pilot). This checks genuinely occurring seeds.
        depth=2 if stage=='inversion-depth2' else r['depth']-1
        need(depth in (2,3),'unexpected proof seed depth for this pilot')
        base=patch(ch,depth)
        need(len(base)==r['initial_language_size'],'explicit patch language size differs')
        chain=A.freeze(r['chain']);expanded=replay(ch,base,chain,stage)
        counts[stage]+=1
        if row['membership']=='new_off_halfturn' and stage=='diagonal' and rep is None:
            rep={'table':row,'record':r,'explicit_seed_patch_level':depth,'explicit_seed_contacts':sorted(base),'steps':expanded}
            # Negative controls: corrupted terminal parity and omitted
            # seed prerequisites must be rejected, not accepted silently.
            for bad_base,bad_chain,label in [(set(),chain,'empty seed language'),
                (base,chain[:-1],'no terminal offset')]:
                try:replay(ch,bad_base,bad_chain,stage)
                except ValueError:print('CORRUPTION CONTROL PASS',label,flush=True)
                else:raise ValueError('corruption not detected')
        if len(seen)%144==0:print('REPLAY',len(seen),dict(counts),flush=True)
    need(coverage=={(i,b,a,c) for i in (0,6109) for b in ('identity','halfturn') for a in range(12) for c in range(12)},'coverage')
    summary=json.loads((OUT/'summary.json').read_text());need(dict(counts)==summary['stage_counts'],'stage count mismatch')
    need(rep is not None,'new diagonal representative missing')
    (OUT/'representative-new-diagonal.json').write_text(json.dumps(rep,indent=2,sort_keys=True)+'\n')
    print('PASS independent explicit-patch replay',dict(counts),'unique',len(seen),'seconds',round(time.perf_counter()-start,3),flush=True)
if __name__=='__main__':main()
