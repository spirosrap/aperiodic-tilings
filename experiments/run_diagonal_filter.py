from pathlib import Path
import os
WORK=Path(os.environ.get("CHAIR_DIAGONAL_WORK",".work/diagonal-study"))
WORK.mkdir(parents=True,exist_ok=True)
from diagonal_closure_filter import *
import multiprocessing as mp
import os
def setup(T):
 global templates
 templates=T
def worker(row):
 ch=Chair(4,{deep(k):deep(v) for k,v in row['frames']});P=deep(row['P0'])
 return row['index'],test(ch,P,templates)
if __name__=='__main__':
 t0=perf_counter();Gs=[(tuple(range(4)),s) for s in product((1,-1),repeat=4) if s.count(-1)%2==0]
 templates=[]
 for G in Gs:
  r=gen(G);templates.extend(r);print('geometry',G,len(r),flush=True)
 rows=sorted([json.loads(x) for x in open(str(WORK/'z4-survivors.jsonl'))],key=lambda x:x['index']);c=Counter()
 assert len(rows)==200
 with mp.Pool(6,initializer=setup,initargs=(templates,)) as pool,open(str(WORK/'diagonal4-results.jsonl'),'w') as f:
  for i,res in pool.imap_unordered(worker,rows,chunksize=1):
   c['tested']+=1;c['rejected' if res else 'survived']+=1
   f.write(json.dumps({'index':i,'witness':res})+'\n');f.flush()
   if c['tested']%10==0 or c['tested']==1:print(dict(c),round(perf_counter()-t0,2),flush=True)
 print('FINAL',dict(c),round(perf_counter()-t0,2),flush=True)
