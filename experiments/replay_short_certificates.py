"""Verify all committed short chains using original exact cell geometry.
By default recomputes the upstream hierarchical contact language for every
certificate; --cached-language checks against the committed initial languages.
Use PYTHONPATH=.work/upstream python3 experiments/replay_short_certificates.py.
"""
import argparse,json
from pathlib import Path
from collections import Counter
from verify_diagonal_witnesses import deep,verify,Chair,language
def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('--cached-language',action='store_true')
 parser.add_argument('--cyclic',action='store_true',help='Replay the final 48 cyclic-rotation short certificates')
 args=parser.parse_args()
 folder=Path(__file__).resolve().parents[1]/'evidence'/'diagonal-study'
 rows={r['index']:r for r in map(json.loads,(folder/'z4-survivors.jsonl').open())}
 certs=list(map(json.loads,(folder/'short-certificates.jsonl').open()))
 rem=json.loads((folder/'remaining-indices.json').read_text())
 assert len(rows)==200 and len(certs)==152 and len(rem)==48
 assert set(rows)=={c['index'] for c in certs}|set(rem)
 assert {c['index'] for c in certs}.isdisjoint(rem)
 if args.cyclic:
  certs=list(map(json.loads,(folder.parent/'cyclic-study'/'short-certificates.jsonl').open()))
  assert len(certs)==48 and {c['index'] for c in certs}==set(rem)
  rem=[]
 counts=Counter()
 for c in certs:
  i=c['index'];row=rows[i]
  assert c['frames']==row['frames']
  ch=Chair(4,{deep(k):deep(v) for k,v in row['frames']})
  P=set(deep(row['P0']))
  if not args.cached_language:
   computed,_=language(ch,verbose=False)
   assert P==computed
  chain=deep(c['chain'])
  assert verify(ch,P,chain)
  counts[len(chain)]+=1
 print('Exact contact proof replay:',sum(counts.values()),'passed;',len(rem),'inconclusive')
 print('Proof lengths:',dict(sorted(counts.items())))
if __name__=='__main__':main()
