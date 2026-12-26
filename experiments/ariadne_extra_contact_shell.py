#!/usr/bin/env python3
"""Bounded search for legal registered covers of one or two fixed tiles in the
forced relaxed panel-profile language. A finite shell is not an infinite tiling.
Also directly reproduces the hierarchy-generated 80 contacts from child geometry.
"""
import argparse,json,runpy,pathlib,itertools,collections,time
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1]
m=runpy.run_path(str(ROOT/'experiments/f129_global_bridge_audit.py'));cells=m['cells'];boundary=m['boundary'];compose=m['compose'];relative=m['relative'];root=m['IDENT'];I=m['I']
q=(I,(2,0,0,0));
def readposes(data):return {(tuple(g),tuple(t)) for g,t in data}
def hierarchy():
 model=runpy.run_path(str(ROOT/'lean/F129/u_pr_cnf.py'));kids=model['kids']
 seed={relative(a,b) for a in kids for b in kids if a!=b and boundary(a)&cells(b)};hist=[len(seed)]
 for _ in range(5):
  nxt=set(seed)
  for g,t in seed:
   right=[compose((g,tuple(2*x for x in t)),b) for b in kids]
   for a in kids:
    for b in right:
     assert not cells(a)&cells(b)
     if boundary(a)&cells(b):nxt.add(relative(a,b))
  hist.append(len(nxt))
  if nxt==seed:break
  seed=nxt
 src=readposes(json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/atlas-output.json').read_text())['closure'][0]['poses'])
 assert seed==src and hist==[52,74,80,80]
 return hist

def cover(allowed,fix,targets,limit):
 def legal(a,b):
  return a==b or not cells(a)&cells(b) and (not boundary(a)&cells(b) or relative(a,b) in allowed)
 assert all(legal(a,b) for a in fix for b in fix)
 skin=sorted(set().union(*(boundary(x) for x in targets))-set().union(*(cells(x) for x in fix))); ix={x:i for i,x in enumerate(skin)}
 if not skin:return {'status':'found','nodes':1,'tiles':fix}
 def mask(p):return sum(1<<ix[x] for x in cells(p) if x in ix)
 cand=sorted({compose(x,p) for x in targets for p in allowed}-set(fix));cand=[p for p in cand if mask(p) and all(legal(p,x) for x in fix)]
 hits=[mask(p) for p in cand];sup=[set(i for i,h in enumerate(hits) if h>>k&1) for k in range(len(skin))];n=0;bounded=False
 def dfs(rem,avail,chosen):
  nonlocal n,bounded
  n+=1
  if n>limit:bounded=True;return None
  if not rem:return tuple(chosen)
  missing=[k for k in range(len(skin)) if rem>>k&1];k=min(missing,key=lambda k:len(sup[k]&avail));options=sorted(sup[k]&avail,key=lambda j:(-bin(hits[j]).count("1"),cand[j]))
  for i in options:
   if hits[i]&rem!=hits[i]:continue
   p=cand[i];remaining={j for j in avail if j!=i and not hits[i]&hits[j] and legal(p,cand[j])}
   v=dfs(rem^hits[i],remaining,chosen+[i])
   if v is not None:return v
   if bounded:return None
  return None
 start=time.monotonic();res=dfs((1<<len(skin))-1,set(range(len(cand))),[])
 result={'status':'found' if res is not None else 'limit' if bounded else 'exhaustive_no_cover','nodes':n,'seconds':round(time.monotonic()-start,3),'required_cells':len(skin),'candidate_poses':len(cand),'fixed':fix,'target_roots':targets}
 if res is not None:
  poses=list(fix)+[cand[i] for i in res];assert len(poses)==len(set(poses));assert all(legal(a,b) and legal(b,a) for i,a in enumerate(poses) for b in poses[i+1:]);own=collections.Counter(c for p in poses for c in cells(p));assert max(own.values())==1;assert all(own[c]==1 for c in skin);result['tiles']=poses;result['direct_replay']=True
 return result

def lattice_test(allowed):
 # Translation periodic supports U+kernel f; each marked copy uses a proper
 # coordinate permutation preserving the 15-cell support. A missing edge type
 # disproves this restricted periodic-support construction only.
 even=[g for g in itertools.permutations(I) if m['proper'](g)]
 neighbors=[]
 for d in itertools.product(range(-2,3),repeat=4):
  if d==(0,0,0,0) or sum(2**i*d[i] for i in range(4))%15:continue
  p=(I,d)
  if not cells(root)&cells(p) and boundary(root)&cells(p):neighbors.append(d)
 counts=[]
 for d in neighbors:
  pairs=[(g,h) for g in even for h in even if relative((g,(0,)*4),(h,d)) in allowed]
  counts.append({'translation':d,'compatible_marked_pairs':len(pairs)})
 return {'restricted_support':'U+ker(x0+2x1+4x2+8x3 mod 15); proper coordinate permutations only','edge_types':len(counts),'impossible_edge_types':sum(not c['compatible_marked_pairs'] for c in counts),'edges':counts}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=P);ap.add_argument('--nodes',type=int,default=10000);a=ap.parse_args();data=json.loads((ROOT/'evidence/ariadne-panel-key-pilot/panel-profiles.json').read_text());allowed=readposes(data['accepted_poses']);assert len(allowed)==1896 and q in allowed
 original=readposes(json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/atlas-output.json').read_text())['closure'][-1]['poses']);assert q not in original
 hist=hierarchy();print('Hierarchy',hist,flush=True)
 first=cover(allowed,[root,q],[root],a.nodes);print('First', {k:v for k,v in first.items() if k!='tiles'},flush=True)
 both=cover(allowed,[root,q],[root,q],a.nodes);print('Both', {k:v for k,v in both.items() if k!='tiles'},flush=True)
 lat=lattice_test(allowed);print('Lattice',lat['edge_types'],lat['impossible_edge_types'],flush=True)
 a.out.write_text(json.dumps({'hierarchy_contact_sizes':hist,'first_shell':first,'both_root_shells':both,'restricted_periodic_support':lat,'caveat':'Finite legal shell witnesses do not prove infinite extension; restricted periodic support failure does not prove absence of other periodic tilings.'},indent=2)+'\n')
