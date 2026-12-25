from pathlib import Path
import os
WORK=Path(os.environ.get("CHAIR_DIAGONAL_WORK",".work/diagonal-study"))
WORK.mkdir(parents=True,exist_ok=True)
from diagonal_closure_filter import *
from collections import Counter
import json
from time import perf_counter
def minimize(ch,P0,w):
 P0=set(P0);chain=deep(w['proof'])
 targets={(G,tuple(x//2 for x in t)):i for i,(G,t,_) in enumerate(chain)}
 final=(deep(w['G']),deep(w['t']),deep(w['pairs']))
 needed=set()
 def visit(step,limit):
  for p in deps(ch,*step):
   if p in P0:continue
   j=targets[p];assert j<limit
   if j not in needed:
    needed.add(j);visit(chain[j],j)
 visit(final,len(chain))
 return [chain[i] for i in sorted(needed)]+[final]
def verify(ch,P0,chain):
 P=set(P0)
 for i,(g,t,pairs) in enumerate(chain):
  assert det(g)==1
  got=direct(ch,g,t);assert got and tuple(sorted(pairs))==got
  required=deps(ch,g,t,got);assert required<=P
  odd=any(x%2 for x in t)
  if i==len(chain)-1:assert odd
  else:
   assert not odd
   P.add((g,tuple(x//2 for x in t)))
 return True
if __name__=='__main__':
 rows={r['index']:r for r in map(json.loads,open(str(WORK/'z4-survivors.jsonl')))}
 results=list(map(json.loads,open(str(WORK/'diagonal4-results.jsonl'))))
 assert len(rows)==200 and len(results)==200 and set(rows)=={r['index'] for r in results}
 c=Counter();t0=perf_counter()
 with open(str(WORK/'short-certificates.jsonl'),'w') as f:
  for result in sorted(results,key=lambda r:r['index']):
   i=result['index'];w=result['witness'];r=rows[i]
   if not w:
    c['survived']+=1;continue
   ch=Chair(4,{deep(k):deep(v) for k,v in r['frames']});P=deep(r['P0'])
   chain=minimize(ch,P,w)
   assert verify(ch,P,chain)
   c[len(chain)]+=1
   f.write(json.dumps({'index':i,'frames':r['frames'],'chain':chain})+'\n')
 print('short proof length distribution (includes final odd pose):',dict(c),'seconds',round(perf_counter()-t0,3),flush=True)
