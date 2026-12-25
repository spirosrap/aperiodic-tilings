"""Independent guarded-proof verifier. Standard library; no finder imports.
Rebuild frames, finite seed language, rule guard masks and terminal contacts.
No new parent search: only the saved 19 even poses and 2 odd poses.
"""
import hashlib,itertools,json,time
from pathlib import Path
from functools import lru_cache
from collections import defaultdict,Counter
from fractions import Fraction

ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'four-contact-guard-fiber'
U=tuple(v for v in itertools.product(range(2),repeat=4) if v!=(1,1,1,1))
I=(1,2,3,4);Z=(0,0,0,0);ALL=(1<<48)-1
G=(-1,-2,3,4);E0=(1,0,0,0);E1=(0,1,0,0)
DIR=tuple(tuple(s if i==j else 0 for i in range(4)) for j in range(4) for s in (-1,1))
PLUS=DIR[1::2]
def need(c,m):
    if not c:raise ValueError(m)
def freeze(x):return tuple(freeze(y) for y in x) if isinstance(x,list) else x
def lines(p):return [json.loads(l) for l in p.read_text().splitlines() if l]
def parity(p):return (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
def det(g):return parity(tuple(abs(x)-1 for x in g))*(-1)**sum(x<0 for x in g)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sign(x):return 1 if x>0 else -1
def frame_table(b,i,j,a,t):
    odd=[p for p in itertools.permutations(range(4)) if parity(p)==-1]
    zero=(0,1,2,3) if b==0 else (2,3,0,1);fr={'0':(0,1,2,3)}
    reps=[((0,0,0,0),zero),((0,0,0,1),(0,1,3,2)),((0,0,1,1),(0,3,1,2)),((0,1,0,1),a),((0,1,1,1),t)]
    for v,p in reps:
        for k in range(4):
            w=tuple(v[(l-k)%4] for l in range(4));r=tuple((p[(l-k)%4]+k)%4 for l in range(4))
            need(w not in fr or fr[w]==r,'orbit stabilizer')
            fr[w]=r
    fr[(1,0,0,0)]=odd[i];fr[(0,0,1,0)]=odd[j]
    need(set(fr)=={'0',*U} and all(parity(fr[v])==(-1)**sum(v) for v in U),'table parity/domain')
    return fr
def children(fr):
    ch=[(I,(1,1,1,1))]
    ch += [(tuple((u+1)*(-1 if v[k] else 1) for k,u in enumerate(fr[v])),tuple(4*x for x in v)) for v in U]
    need(all(det(g)==1 for g,t in ch),'child proper')
    return tuple(ch)
def transform(g,t,v):
    return tuple(min(sign(k)*v[abs(k)-1],sign(k)*(v[abs(k)-1]+1))+t[j] for j,k in enumerate(g))
def compose(a,b,scale=1):
    g,t=a;h,u=b
    return tuple(sign(k)*h[abs(k)-1] for k in g),tuple(t[j]+scale*sign(k)*u[abs(k)-1] for j,k in enumerate(g))
def rel(a,b):
    g,t=a;h,u=b;r=[None]*4;v=[None]*4
    for j,k in enumerate(g):
        i=abs(k)-1;r[i]=sign(k)*h[j];v[i]=sign(k)*(u[j]-t[j])
    return tuple(r),tuple(v)
def inverse(p):return rel(p,(I,Z))
def owner(poses):
    d={}
    for i,(g,t) in enumerate(poses):
        for u in U:
            c=transform(g,t,u);need(c not in d,'overlap');d[c]=i
    return d
def inner(o):
    return {(i,o[w]) for v,i in o.items() for d in DIR if (w:=add(v,d)) in o and o[w]!=i}
# The reference owner is reconstructed from bare children using actual occupancy.
REF=owner(children(frame_table(0,5,1,(0,1,2,3),(0,1,3,2))))
need(set(REF)=={v for v in itertools.product(range(4),repeat=4) if min(v)<2},'reference shape')
INNER=inner(REF)
@lru_cache(None)
def cross(g,t):
    B={transform(g,t,v):i for v,i in REF.items()}
    if set(REF)&set(B):return None
    return tuple(sorted({(i,B[w]) for v,i in REF.items() for d in DIR if (w:=add(v,d)) in B}))
def requirements(ch,p):
    pairs=cross(*p);need(pairs,'not genuine panel contact')
    b=[compose(p,a) for a in ch]
    return frozenset(q for i,j in pairs for q in (rel(ch[i],b[j]),rel(b[j],ch[i])))
def seeds(ch):
    P={rel(ch[i],ch[j]) for i,j in INNER}
    for _ in range(2):
        P=P|{q for g,t in P for q in requirements(ch,(g,tuple(2*x for x in t)))}
    return P
def explicit_patch(ch,depth):
    poses=[(I,Z)]
    for d in range(depth-1,-1,-1):poses=[compose(p,q,2**d) for p in poses for q in ch]
    o=owner(poses)
    return {rel(poses[i],poses[j]) for i,j in inner(o)}
def encode(m):return {freeze(q):int(v,16) for q,v in m}
def variants(x):return {freeze(q):int(v,16) for q,v in x}
def interval_control(g,t):
    # Direct closed interval endpoints; no lower-corner helper or halo.
    B=[]
    for v,j in REF.items():
        axes=[]
        for l,k in enumerate(g):
            u=v[abs(k)-1];a=sign(k)*u+t[l];b=sign(k)*(u+1)+t[l]
            axes.append((min(a,b),max(a,b)))
        B.append((axes,j))
    pair=set();faces=edges=vol=0
    for v,i in REF.items():
        for axes,j in B:
            L=[min(x+1,b)-max(x,a) for x,(a,b) in zip(v,axes)]
            if min(L)<0:continue
            zeros=L.count(0)
            if zeros==0:vol+=1
            elif zeros==1:faces+=1;pair.add((i,j))
            else:edges+=1
    return vol,faces,edges,pair
def main():
    start=time.perf_counter();m=json.loads((OUT/'manifest.json').read_text());cert=json.loads((OUT/'guard-proof.json').read_text())
    pool=freeze(m['even_parent_pool']);domain=freeze(m['domain']);strata=freeze(m['strata'])
    need(hashlib.sha256((E/'four-hard-bases'/'results.jsonl').read_bytes()).hexdigest()==m['pool_source_sha256'],'pool source digest')
    src=[r for r in lines(E/'four-hard-bases'/'results.jsonl') if r['stage']=='diagonal']
    need(tuple(sorted({freeze(p) for r in src for p in r['chain'] if all(x%2==0 for x in p[1])}))==pool,'pool derivation')
    alt=((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0));odd=tuple(p for p in itertools.permutations(range(4)) if parity(p)==-1)
    need(domain==tuple(itertools.product(alt,odd)) and strata==tuple(itertools.product(range(2),(5,10),(1,6))),'fiber domain')
    need(len(cert)==8 and tuple(tuple(r['stratum']) for r in cert)==strata,'strata')
    # Independent boundary controls: two actual odd contacts, an edge-only
    # contact, and a disallowed positive-volume overlap.
    control=[]
    for t,expected in ((E0,(0,16)),(E1,(0,16)),(Z,(0,0)),((1,1,0,0),(16,64))):
        v,f,e,p=interval_control(G,t)
        need((v,f)==expected if t!=(1,1,0,0) else v>0,'boundary count')
        if t in (E0,E1):
            need(p=={(1,1),(2,2),(3,3),(4,4)} and cross(G,t)==tuple(sorted(p)),'terminal pair set')
            need(any(Fraction(x,2).denominator==2 for x in t),'half-integer translation')
        elif t==Z:need(e>0 and cross(G,t)==(),'edge-only contact')
        else:need(cross(G,t) is None,'overlap cannot be contact')
        control.append({'G':G,'T':t,'volume_cell_pairs':v,'face_cell_pairs':f,'lower_dimensional_cell_pairs':e,'face_owner_pairs':sorted(p)})
        print('BOUNDARY PASS',t,v,f,e,flush=True)
    ids=set();matched=0;membership=Counter();new=0;overlap=0
    prev={r['table_id'] for folder in ('independent-singletons','four-hard-bases') for r in lines(E/folder/'tables.jsonl')}
    rounds_expected=[[1,3,4,6,8,10,11,12,13,14,16,18],[0,2,5,7,9,15,17]]
    for record,(b,i,j) in zip(cert,strata):
        seedmask=defaultdict(int);rulemask=[defaultdict(int) for p in pool];termmask=defaultdict(int)
        terminal=(G,E0 if j==1 else E1);need(freeze(record['terminal'])==terminal,'wrong terminal')
        for k,(a,t) in enumerate(domain):
            fr=frame_table(b,i,j,a,t);ch=children(fr)
            need(owner(ch)==REF,'actual child partition')
            key=tuple(fr[v] for v in ('0',*U));h=hashlib.sha256(json.dumps(key,separators=(',',':')).encode()).hexdigest()
            need(h==record['tables'][k]['id'] and h not in ids,'ID');ids.add(h)
            half=tuple((fr[(1,0,0,0)][(l-2)%4]+2)%4 for l in range(4))==fr[(0,0,1,0)]
            mbr='cyclic' if (i,j)==(10,1) else 'strict' if half else 'off_halfturn'
            need(record['tables'][k]['membership']==mbr and record['tables'][k]['previous_pilot']==(h in prev),'table membership')
            membership[mbr]+=1
            if mbr=='off_halfturn':
                if h in prev:overlap+=1
                else:new+=1
            L=seeds(ch)
            if k==0 and (b,i,j) in ((0,5,1),(1,10,6)):
                need(L==explicit_patch(ch,3),'direct explicit L3 control')
                print('EXPLICIT L3 CONTROL PASS',b,i,j,len(L),flush=True)
            for q in L:seedmask[q]|=1<<k
            for l,p in enumerate(pool):rulemask[l][tuple(sorted(requirements(ch,p))) ]|=1<<k
            R=requirements(ch,terminal)
            expected={rel(ch[l],compose(terminal,ch[l])) for l in (1,2,3,4)}
            need(R==expected and all(inverse(q)==q for q in R),'terminal formula/involution')
            termmask[tuple(sorted(R))]|=1<<k
        need(dict(seedmask)==encode(record['seed_guards']),'exact seed masks')
        need(all(freeze(q['parent'])==p and dict(r)==variants(q['variants']) for p,r,q in zip(pool,rulemask,record['rules'])),'exact guarded dependencies')
        need(dict(termmask)==variants(record['terminal_variants']),'terminal masks')
        # Independently check the asserted two uniform rounds using intersections
        # of masks, NOT the generator's worklist or per-table diagonal finder.
        P=dict(seedmask)
        need(len(record['rounds'])==2,'round count')
        for round_ids,rr in zip(rounds_expected,record['rounds']):
            need([p for p,g in rr]==round_ids and all(int(g,16)==ALL for p,g in rr),'nonuniform round')
            Q=dict(P)
            for l in round_ids:
                mask=0
                for R,guard in rulemask[l].items():
                    v=guard
                    for z in R:v &= P.get(z,0)
                    mask|=v
                need(mask==ALL,'round missing parameter guard')
                g,t=pool[l];need(det(g)==1 and all(x%2==0 for x in t),'even parent')
                q=(g,tuple(x//2 for x in t));Q[q]=ALL;Q[inverse(q)]=ALL
            P=Q
        for R,guard in termmask.items():
            need(all(P.get(q,0)&guard==guard for q in R),'terminal prerequisite missing')
        need(int(record['terminal_covered'],16)==ALL,'terminal coverage')
        matched+=48;print('GUARDED PROOF PASS',b,i,j,48,flush=True)
    need(len(ids)==matched==384,'fiber coverage')
    result={'covered':matched,'membership':dict(membership),'new_off_halfturn':new,'previous_off_halfturn':overlap,'boundary_controls':control,
       'elapsed_seconds':round(time.perf_counter()-start,3)}
    (OUT/'independent-check.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print('PASS independent bounded guard certificate',matched,'seconds',result['elapsed_seconds'],flush=True)
if __name__=='__main__':main()
