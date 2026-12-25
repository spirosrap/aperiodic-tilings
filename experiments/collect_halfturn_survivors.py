from pathlib import Path
import os
WORK=Path(os.environ.get("CHAIR_DIAGONAL_WORK",".work/diagonal-study"))
WORK.mkdir(parents=True,exist_ok=True)
import multiprocessing as mp,json,time,itertools
from central_inversion_filter import *
import symsearch4 as S
def conj(g,p):return S.pcompose(S.pcompose(g,p),S.pinv(g))
S.conj=conj
def evaluate(row):
 ix,fr=row
 ch=Chair(4,fr)
 if check(ch,zero_contacts(ch,2)) is not None:return ix,2,None
 if check(ch,zero_contacts(ch,3)) is not None:return ix,3,None
 P,_=language(ch,verbose=False)
 if check(ch,P) is not None:return ix,4,None
 return ix,0,{'frames':[[k,v] for k,v in fr.items()], 'P0':list(sorted(P))}
if __name__=='__main__':
 G,orbs,opts,total=S.enumerate_assignments([(1,2,3,0)])
 # The outer zero-index child is distinct from the central translated child.
 assert orbs[0]==[(0,0,0,0)]
 opts[0]=[(2,3,0,1)]
 assert total==6912
 rows=[(i,S.build(orbs,opts,choice,G)) for i,choice in enumerate(itertools.product(*opts))]
 start=time.perf_counter();counts=Counter();surv=[]
 with mp.Pool(4) as p,open(str(WORK/'z4-survivors.jsonl'),'w') as f:
  for ix,stage,data in p.imap_unordered(evaluate,rows,chunksize=8):
   counts[stage]+=1
   if stage==0:f.write(json.dumps({'index':ix,**data})+'\n');f.flush();surv.append(ix)
   if sum(counts.values())%500==0:print(sum(counts.values()),dict(counts),round(time.perf_counter()-start,1),flush=True)
 print('COMPLETE',total,dict(counts),round(time.perf_counter()-start,3),flush=True)
 assert counts[2]==5448 and counts[3]==1248 and counts[4]+counts[0]==216
