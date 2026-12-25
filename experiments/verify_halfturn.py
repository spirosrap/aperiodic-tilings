from verify_diagonal_witnesses import *
from pathlib import Path
from collections import Counter
rows={r['index']:r for r in map(json.loads,(WORK/'z4-survivors.jsonl').open())}
d={r['index']:r['witness'] for r in map(json.loads,(WORK/'diagonal4-results.jsonl').open())}
c={r['index']:r['witness'] for r in map(json.loads,(WORK/'cyclic48-results.jsonl').open())}
assert set(d)==set(rows) and set(c)=={i for i,w in d.items() if not w}
stats=Counter();lens=Counter()
with (WORK/'short-certificates.jsonl').open('w') as f:
 for i,r in sorted(rows.items()):
  stage='diagonal' if d[i] else 'cyclic'
  w=d[i] or c[i]
  if not w:
   stats['inconclusive']+=1;continue
  ch=Chair(4,{deep(k):deep(v) for k,v in r['frames']});P=deep(r['P0'])
  chain=minimize(ch,P,w);assert verify(ch,P,chain)
  stats[stage]+=1;lens[len(chain)]+=1
  f.write(json.dumps({'index':i,'frames':r['frames'],'stage':stage,'chain':chain})+'\n')
print('verified',dict(stats),'proof lengths',dict(sorted(lens.items())))
