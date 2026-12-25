"""Replay the 196 exact half-turn hard-case certificates."""
import argparse,json
from pathlib import Path
from collections import Counter
from verify_diagonal_witnesses import deep,verify,Chair,language
p=argparse.ArgumentParser();p.add_argument('--cached-language',action='store_true');args=p.parse_args()
folder=Path(__file__).resolve().parents[1]/'evidence'/'halfturn-study'
rows={r['index']:r for r in map(json.loads,(folder/'z4-survivors.jsonl').open())}
certs=list(map(json.loads,(folder/'short-certificates.jsonl').open()))
assert len(rows)==len(certs)==196 and set(rows)=={r['index'] for r in certs}
counts=Counter()
for c in certs:
 row=rows[c['index']];assert row['frames']==c['frames']
 fr={deep(k):deep(v) for k,v in row['frames']}
 assert fr['0']==(0,1,2,3) and fr[(0,0,0,0)]==(2,3,0,1)
 ch=Chair(4,fr);P=set(deep(row['P0']))
 if not args.cached_language:
  computed,_=language(ch,verbose=False);assert computed==P
 assert verify(ch,P,deep(c['chain']))
 counts[c['stage']]+=1
assert counts=={'diagonal':148,'cyclic':48}
print('Exact contact proof replay:',dict(counts),'all passed')
