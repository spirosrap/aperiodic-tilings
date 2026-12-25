"""Transport the saved 384-table guard certificate under the exact global
coordinate stabilizer. Only finite parameter/ID algebra; no geometry search."""
import hashlib,itertools,json
from pathlib import Path
from collections import Counter
import audit_cyclic_independent as A
import independent_singletons_pilot as B
import four_contact_guard_fiber as F
from audit_singleton_relaxation import singleton,ODD,HALF
from full_singleton_relaxation import hash_key
ROOT=Path(__file__).resolve().parents[1];E=ROOT/'evidence';OUT=E/'coordinate-conjugation'
ID=(0,1,2,3);R=(0,3,2,1);SIG=(1,2,3,0)
H=(ID,R,(2,1,0,3),HALF)
def need(x,m):
    if not x:raise ValueError(m)
def transport(fr,g):
    return {'0':A.conjugate(g,fr['0']),**{A.move(g,v):A.conjugate(g,p) for v,p in fr.items() if v!='0'}}
def dump(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def main():
    OUT.mkdir(exist_ok=True,parents=True)
    source=E/'four-contact-guard-fiber'/'guard-proof.json'
    proof=json.loads(source.read_text())
    ps=list(itertools.permutations(range(4)))
    normalizer=[p for p in ps if A.conjugate(p,SIG) in (SIG,A.perm_inv(SIG))]
    centralizer=[p for p in ps if A.conjugate(p,HALF)==HALF]
    need(normalizer==centralizer and len(normalizer)==8,'group')
    need(tuple(p for p in normalizer if {p[0],p[2]}=={0,2})==H,'stabilizer')
    seen={g:set() for g in H};maps=[];targets=[];old=set()
    for folder in ('independent-singletons','four-hard-bases'):
        old.update(r['table_id'] for r in A.read_jsonl(E/folder/'tables.jsonl'))
    for s in proof:
        b,i,j=s['stratum']
        need(s['terminal_covered_count']==48 and s['uniform_all'],'unproved source')
        for k,(a,t) in enumerate(F.DOMAIN):
            fr=F.table(b,i,j,a,t);h=hash_key(A.table_key(fr))
            need(h==s['tables'][k]['id'],'source ID')
            row={'source_id':h,'source_stratum':[b,i,j],'source_k':k,'images':[]}
            for g in H:
                q=transport(fr,g);hq=hash_key(A.table_key(q))
                # Family membership: recover the cyclic base, ensure other
                # representatives/branch and retained relation are unchanged.
                base=B.reconstruct(q)
                need(q['0']==ID and q[(0,0,0,0)] in (ID,HALF),'branch')
                need(g in H,'transport scope')
                seen[g].add(hq);row['images'].append({'g':g,'id':hq})
                if g==R:
                    ix,jx=(ODD.index(q[singleton(0)]),ODD.index(q[singleton(2)]))
                    need(q[singleton(3)]==(3,1,2,0) and q[(0,0,1,1)]==(2,1,3,0) and ix in (3,11) and jx in (0,8),'reflected fiber definition')
                    half=q[singleton(2)]==A.conjugate(HALF,q[singleton(0)])
                    mem='cyclic' if base==q else 'strict' if half else 'off_halfturn'
                    targets.append({'source_id':h,'source_stratum':[b,i,j],'source_k':k,'g':g,'target_id':hq,'branch':b,
                       'singleton_slots':[ix,jx],'alternating_rep':q[(0,1,0,1)],'triple_rep':q[(0,1,1,1)],
                       'membership':mem,'previous_pilot':hq in old,'frames':list(q.items())})
            maps.append(row)
    need(all(len(s)==384 for s in seen.values()),'bijection')
    need(seen[ID]==seen[HALF] and seen[R]==seen[(2,1,0,3)] and not seen[ID]&seen[R],'fiber orbit')
    need(len({t['target_id'] for t in targets})==384,'duplicate reflected')
    need(len({(t['branch'],*t['singleton_slots'],t['alternating_rep'],t['triple_rep']) for t in targets})==384,'target coordinates')
    # Exact failure witnesses for non-global permutations: every outsider
    # either changes half-turn zero frame or exchanges the singleton pairs.
    neg=[]
    for g in ps:
        if g in H:continue
        q0=transport(F.table(1,5,1,*F.DOMAIN[0]),g)
        if q0[(0,0,0,0)] not in (ID,HALF):reason='outer-zero frame'
        else:
            need(q0[singleton(1)]!=A.conjugate(HALF,q0[singleton(3)]),'retained-pair outsider control')
            reason='retained singleton relation'
        neg.append({'g':g,'violated_constraint':reason,'outer_zero':q0[(0,0,0,0)],
                    'e1':q0[singleton(1)],'expected_e1':A.conjugate(HALF,q0[singleton(3)])})
    need(Counter(r['violated_constraint'] for r in neg)=={'outer-zero frame':16,'retained singleton relation':4},'outsider controls')
    (OUT/'transport-map.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in maps))
    (OUT/'reflected-fiber.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in targets))
    dump(OUT/'outsider-controls.json',neg)
    counts=Counter(t['membership'] for t in targets);prior=sum(t['membership']=='off_halfturn' and t['previous_pilot'] for t in targets)
    summary={'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'normalizer':normalizer,'global_stabilizer':H,
       'source_tables':384,'reflected_tables':384,'orbit_union':768,'reflected_membership':dict(counts),
       'prior_off_halfturn':prior,'new_exclusions':counts['off_halfturn']-prior,
       'outsider_controls':dict(Counter(r['violated_constraint'] for r in neg)),
       'candidate_searches_run':0}
    need(counts=={'cyclic':96,'strict':96,'off_halfturn':192} and prior==4,'count')
    dump(OUT/'summary.json',summary)
    print('PASS transport count',json.dumps(summary,sort_keys=True),flush=True)
if __name__=='__main__':main()
