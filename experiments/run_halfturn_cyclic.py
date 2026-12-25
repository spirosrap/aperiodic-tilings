from diagonal_closure_filter import *
import multiprocessing as mp
from pathlib import Path
def setup(T):
 global templates
 templates=T
def worker(row):
 ch=Chair(4,{deep(k):deep(v) for k,v in row['frames']});P=deep(row['P0'])
 return row['index'],test(ch,P,templates)
if __name__=='__main__':
 t0=perf_counter();cycs=[tuple((i+k)%4 for i in range(4)) for k in range(4)]
 Gs=[(p,s) for p in cycs for s in product((1,-1),repeat=4) if det((p,s))==1]
 templates=[]
 for G in Gs:
  r=gen(G);templates.extend(r)
 print('proper signed cyclic frames',len(Gs),'templates',len(templates),'seconds',round(perf_counter()-t0,2),flush=True)
 prior=[r['index'] for r in map(json.loads,(WORK/'diagonal4-results.jsonl').open()) if not r['witness']]
 rows=sorted([json.loads(x) for x in open(str(WORK/'z4-survivors.jsonl')) if json.loads(x)['index'] in prior],key=lambda x:x['index'])
 assert len(rows)==len(prior)
 c=Counter()
 with mp.Pool(4,initializer=setup,initargs=(templates,)) as pool,open(str(WORK/'cyclic48-results.jsonl'),'w') as f:
  for i,res in pool.imap_unordered(worker,rows,chunksize=1):
   c['tested']+=1;c['rejected' if res else 'survived']+=1
   f.write(json.dumps({'index':i,'witness':res})+'\n');f.flush()
   if c['tested']%4==0 or c['tested']==1:print(dict(c),round(perf_counter()-t0,2),flush=True)
 print('FINAL',dict(c),round(perf_counter()-t0,2),flush=True)
