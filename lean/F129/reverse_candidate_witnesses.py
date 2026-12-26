"""Generate candidate-complete reverse C1 witnesses for F129 only.
Completeness is conditional on the affine identity and on a touching
parent interface having an actually touching pair of children. No new
orientation-table search. A future kernel checker must prove those facts
and verify every witness; this is not a Lean proof.
"""
import itertools, json, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from experiments.f129_global_bridge_audit import (compose,inverse,relative,cells,
                                                  plus,DIR)
evidence=Path(__file__).resolve().parents[2]/'evidence'/'f129-global-bridge-2026-12-26'
table=json.loads((evidence/'frame-table.json').read_text())
atlas=json.loads((evidence/'atlas-output.json').read_text())
kids=[((1,2,3,4),(1,1,1,1))]
for v in itertools.product((0,1),repeat=4):
    if all(v):continue
    kids.append((tuple((1-2*b)*(int(a)+1) for a,b in zip(table[''.join(map(str,v))],v)),tuple(4*b for b in v)))
lang=[(tuple(g),tuple(t)) for g,t in atlas['closure'][-1]['poses']]
allowed=set(lang); doubled={(g,tuple(2*x for x in t)) for g,t in lang}
candidates={}
for i,a in enumerate(kids):
    for j,b in enumerate(kids):
        bi=inverse(b)
        for k,r in enumerate(lang):
            q=compose(compose(a,r),bi)
            assert relative(a,compose(q,b))==r
            candidates.setdefault(q,[i,j,k])
root_owners={x:i for i,a in enumerate(kids) for x in cells(a)}
assert len(root_owners)==240
surface=[(x,i,plus(x,d)) for x,i in root_owners.items() for d in DIR if plus(x,d) not in root_owners]
counts=Counter(); records=[]
for q,source in sorted(candidates.items()):
    # Build actual cell ownership of all second-parent children.
    right=[compose(q,b) for b in kids]
    right_owners={x:j for j,b in enumerate(right) for x in cells(b)}
    assert len(right_owners)==240
    overlap=set(root_owners)&set(right_owners)
    if overlap:
        x=min(overlap); i,j=root_owners[x],right_owners[x]
        assert q not in doubled
        records.append({'pose':q,'source':source,'type':'overlap','left':i,'right':j,'cell':x})
        counts['overlap']+=1
    else:
        pairs=sorted({(i,right_owners[y]) for x,i,y in surface if y in right_owners})
        assert pairs
        bad=[(i,j) for i,j in pairs if relative(kids[i],right[j]) not in allowed]
        if bad:
            assert q not in doubled
            i,j=bad[0]
            x,_,y=next((x,k,y) for x,k,y in surface if k==i and right_owners.get(y)==j)
            counts['forbidden_contact']+=1
            records.append({'pose':q,'source':source,'type':'forbidden_contact','left':i,'right':j,'left_cell':x,'right_cell':y,'relative':relative(kids[i],right[j])})
        else:
            assert q in doubled
            counts['accepted']+=1
            records.append({'pose':q,'source':source,'type':'accepted','contacts':len(pairs)})
    cells.cache_clear()
assert counts['accepted']==129
result={'raw':16*129*16,'unique':len(candidates),'counts':dict(counts),'unclassified':0,'records':records}
print(json.dumps(result,separators=(',',':')))
