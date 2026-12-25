"""Independent coordinate transport check. No search/finder imports.
Uses independent guard verifier definitions and direct finite geometry on four controls.
"""
import hashlib,itertools,json
from pathlib import Path
from collections import Counter
import verify_four_contact_guard_fiber as V
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'coordinate-conjugation'
ID=(0,1,2,3);R=(0,3,2,1);S=(1,2,3,0);HALF=(2,3,0,1)
H=(ID,R,(2,1,0,3),HALF)
def need(c,m):
    if not c:raise ValueError(m)
def push(g,v):
    w=[None]*4
    for i,x in enumerate(v):w[g[i]]=x
    return tuple(w)
def conj(g,p):
    q=[None]*4
    for i,x in enumerate(p):q[g[i]]=g[x]
    return tuple(q)
def frmap(g,fr):
    return {'0':conj(g,fr['0']),**{push(g,v):conj(g,p) for v,p in fr.items() if v!='0'}}
def posemap(g,pose):
    h,t=pose;z=[None]*4
    for i,x in enumerate(h):z[g[i]]=(1 if x>0 else -1)*(g[abs(x)-1]+1)
    return tuple(z),push(g,t)
def hashid(fr):
    return hashlib.sha256(json.dumps(tuple(fr[k] for k in ('0',*V.U)),separators=(',',':')).encode()).hexdigest()
ODD=tuple(p for p in itertools.permutations(range(4)) if V.parity(p)==-1)
ALT=((0,1,2,3),(1,0,3,2),(2,3,0,1),(3,2,1,0))
DOMAIN=tuple(itertools.product(ALT,ODD))
def target_table(b,i,j,a,t):
    fr={'0':ID}
    reps=[((0,0,0,0),ID if b==0 else HALF),((0,0,0,1),(3,1,2,0)),((0,0,1,1),(2,1,3,0)),((0,1,0,1),a),((0,1,1,1),t)]
    for v,p in reps:
        for k in range(4):
            g=tuple((i+k)%4 for i in range(4))
            w=push(g,v);q=conj(g,p)
            need(w not in fr or fr[w]==q,'target stabilizer')
            fr[w]=q
    fr[(1,0,0,0)]=ODD[i];fr[(0,0,1,0)]=ODD[j]
    need(all(V.parity(fr[v])==(-1)**sum(v) for v in V.U),'target parity')
    return fr
def rel_membership(fr):
    e0=(1,0,0,0);e2=(0,0,1,0);e3=(0,0,0,1)
    cyc=fr[e0]==conj(S,fr[e3]) and fr[e2]==conj((3,0,1,2),fr[e3])
    return 'cyclic' if cyc else 'strict' if fr[e2]==conj(HALF,fr[e0]) else 'off_halfturn'
def control(g,b,i,j,k,pool,round_ids):
    a,t=DOMAIN[k];fr=V.frame_table(b,i,j,a,t);tfr=frmap(g,fr)
    ch=V.children(fr);ch2=V.children(tfr)
    need({posemap(g,p) for p in ch}==set(ch2),'child-pose covariance')
    need(all(V.det(h)==1 for h,u in ch2),'proper child rotations')
    P=V.seeds(ch);Q=V.seeds(ch2)
    need({posemap(g,p) for p in P}==Q,'finite seed covariance')
    if (b,i,j,k)==(0,5,1,0):
        W=V.explicit_patch(ch,3);W2=V.explicit_patch(ch2,3)
        need(W==P and W2==Q and {posemap(g,p) for p in W}==W2,'materialized L3 control')
    for rd in round_ids:
        nextP=set(P);nextQ=set(Q)
        for l in rd:
            p=pool[l];p2=posemap(g,p)
            req=V.requirements(ch,p);req2=V.requirements(ch2,p2)
            need({posemap(g,r) for r in req}==req2,'actual parent dependency covariance')
            need(req<=P and req2<=Q,'aligned prerequisites')
            c=(p[0],tuple(x//2 for x in p[1]));d=(p2[0],tuple(x//2 for x in p2[1]))
            need(posemap(g,c)==d,'halving covariance')
            nextP.update((c,V.inverse(c)));nextQ.update((d,V.inverse(d)))
        P,Q=nextP,nextQ
    p=((-1,-2,3,4),(1,0,0,0) if j==1 else (0,1,0,0));p2=posemap(g,p)
    req=V.requirements(ch,p);req2=V.requirements(ch2,p2)
    need({posemap(g,r) for r in req}==req2 and req<=P and req2<=Q,'terminal prerequisites')
    need(any(x%2 for x in p2[1]),'terminal parity')
    row={'g':g,'source_stratum':[b,i,j],'source_k':k,'source_id':hashid(fr),'target_id':hashid(tfr),'seed_contacts':len(V.seeds(ch)),
        'aligned_poses':len(pool),'source_terminal':p,'target_terminal':p2}
    print('GEOMETRIC TRANSPORT PASS',row,flush=True)
    return row
def main():
    S0=json.loads((OUT/'summary.json').read_text());proof=json.loads((E/'four-contact-guard-fiber'/'guard-proof.json').read_text())
    manifest=json.loads((E/'four-contact-guard-fiber'/'manifest.json').read_text())
    pool=V.freeze(manifest['even_parent_pool']);rounds=[[r[0] for r in rd] for rd in proof[0]['rounds']]
    pms=tuple(itertools.permutations(range(4)))
    centralizer=tuple(g for g in pms if conj(g,HALF)==HALF)
    need(centralizer==V.freeze(S0['normalizer']) and tuple(g for g in centralizer if {g[0],g[2]}=={0,2})==H,'algebraic group')
    records=V.lines(OUT/'transport-map.jsonl');targets=V.lines(OUT/'reflected-fiber.jsonl')
    need(len(records)==len(targets)==384,'source length')
    direct_target={hashid(target_table(b,i,j,a,t)) for b,i,j in itertools.product(range(2),(3,11),(0,8)) for a,t in DOMAIN}
    need(len(direct_target)==384,'independent target product')
    images={g:set() for g in H};pos=0;counts=Counter()
    prior={r['table_id'] for folder in ('independent-singletons','four-hard-bases') for r in V.lines(E/folder/'tables.jsonl')}
    prior_off=0
    for c in proof:
        b,i,j=c['stratum']
        for k,(a,t) in enumerate(DOMAIN):
            f=V.frame_table(b,i,j,a,t);h=hashid(f);r=records[pos];d=targets[pos];pos+=1
            need(h==r['source_id']==d['source_id']==c['tables'][k]['id'],'source hash')
            for g,entry in zip(H,r['images']):
                q=frmap(g,f);hq=hashid(q)
                need(entry['g']==list(g) and entry['id']==hq,'map mismatch')
                images[g].add(hq)
                if g==R:
                    need(hq==d['target_id'] and q=={V.freeze(k):V.freeze(v) for k,v in d['frames']},'target table mismatch')
                    mem=rel_membership(q);need(d['membership']==mem and d['previous_pilot']==(hq in prior),'membership/history')
                    counts[mem]+=1
                    prior_off+=int(mem=='off_halfturn' and hq in prior)
    need(images[R]==direct_target==images[(2,1,0,3)] and images[ID]==images[HALF] and not images[R]&images[ID],'exact orbit sets')
    need(counts=={'cyclic':96,'strict':96,'off_halfturn':192} and prior_off==4,'independent count')
    print('COMBINATORIAL TRANSPORT PASS 384 source, 384 disjoint image, 188 new IDs',flush=True)
    broken=[]
    for d in json.loads((OUT/'outsider-controls.json').read_text()):
        g=tuple(d['g']);f=V.frame_table(1,5,1,*DOMAIN[0]);q=frmap(g,f)
        need(tuple(d['outer_zero'])==q[(0,0,0,0)] and tuple(d['e1'])==q[(0,1,0,0)],'outside image discrepancy')
        if q[(0,0,0,0)] not in (ID,HALF):reason='outer-zero frame'
        else:
            need(q[(0,1,0,0)]!=conj(HALF,q[(0,0,0,1)]),'retained relation outsider')
            reason='retained singleton relation'
        need(reason==d['violated_constraint'],'broken control reason');broken.append(reason)
    print('OUTSIDER CONTROLS PASS',dict(Counter(broken)),flush=True)
    controls=[control(R,0,5,1,0,pool,rounds),control(R,1,10,6,47,pool,rounds),
              control(HALF,0,10,1,23,pool,rounds),control(HALF,1,5,6,35,pool,rounds)]
    # Deliberately forget translation transport. The true odd pose is on
    # axes 0/3 after reflection; keeping old e1 leaves only edge contact.
    p=((-1,-2,3,4),(0,1,0,0));p2=posemap(R,p)
    need(V.cross(*p2) and V.cross(p2[0],p[1])==(),'broken translation control')
    # Deliberately conjugate permutations but leave child indices unchanged:
    # this is not the image partition of marked child poses.
    fr=V.frame_table(0,5,1,*DOMAIN[0]);wrong={v:conj(R,p) for v,p in fr.items()}
    need(set(V.children(wrong))!={posemap(R,p) for p in V.children(fr)},'broken index control')
    print('CORRUPTION CONTROLS PASS omitted translation; omitted child-index relabelling',flush=True)
    result={'source_tables':384,'reflected_tables':len(direct_target),'new_exclusions':counts['off_halfturn']-prior_off,
        'geometry_controls':controls,'outsider_controls':dict(Counter(broken)),'broken_controls':['omitted translation','omitted child-index relabelling'],
        'scope':'Pure coordinate membership/identity algebra; four explicit seed/parent proof controls only.'}
    (OUT/'independent-check.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print('PASS independent coordinate transport audit',flush=True)
if __name__=='__main__':main()
