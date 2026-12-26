#!/usr/bin/env python3
"""Bounded registered periodic-torus counterexample probe for the 1896-pose
panel relaxation. Only a directly verified covering is a periodic witness.
A bounded failure is not aperiodicity. No unregistered geometry assumed.
"""
import argparse,json,itertools,pathlib,time,functools,collections
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];N=4;I=(1,2,3,4);Z=(0,0,0,0);root=(I,Z)
body=set(itertools.product((1,3),repeat=N))-{(3,)*N};dirs=[tuple(s if i==j else 0 for i in range(N)) for j in range(N) for s in (-1,1)]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def apply(g,x):return tuple((1 if a>0 else -1)*x[abs(a)-1] for a in g)
def inv(g):return tuple(next((i+1)*(1 if g[i]>0 else -1) for i in range(N) if abs(g[i])==j) for j in range(1,N+1))
def rel(p,q):g=inv(p[0]);return apply(g,q[0]),apply(g,tuple(y-x for x,y in zip(p[1],q[1])))
def proper(g):return (sum(x<0 for x in g)+sum(abs(a)>abs(b) for i,a in enumerate(g) for b in g[i+1:]))%2==0
def actual(p):g,t=p;return {tuple((y-1)//2+v for y,v in zip(apply(g,x),t)) for x in body}
def main(period,limit,seconds,out,language):
 assert min(period)>=3;coords=list(itertools.product(*(range(n) for n in period)));V=len(coords);assert V%15==0
 ix={c:i for i,c in enumerate(coords)};L={(tuple(g),tuple(t)) for g,t in json.loads(language.read_text())['accepted_poses']};assert 470<=len(L)<=1896
 wrap=lambda x:tuple(v%n for v,n in zip(x,period));glist=[tuple(a*s for a,s in zip(g,sg)) for g in itertools.permutations(I) for sg in itertools.product((-1,1),repeat=4) if proper(tuple(a*s for a,s in zip(g,sg)))]
 def construct(p):
  a=actual(p);occ={wrap(x):x for x in a};assert len(occ)==15;skin=[add(x,d) for x in a for d in dirs if add(x,d) not in a];return occ,skin,sum(1<<ix[c] for c in occ),sum(1<<ix[c] for c in {wrap(y) for y in skin})
 def checkpair(p,q,a,b,selfpair=False):
  po,skin,pm,ps=a;qo,_,qm,_=b
  if not selfpair and pm&qm:return False
  if not ps&qm:return True
  for x in skin:
   y=qo.get(wrap(x));
   if y is None:continue
   shift=tuple(u-v for u,v in zip(x,y));assert all(s%n==0 for s,n in zip(shift,period))
   if selfpair and shift==Z:continue
   if rel(p,(q[0],add(q[1],shift))) not in L:return False
  return True
 rb=construct(root);assert checkpair(root,root,rb,rb,True)
 start=time.monotonic();cand=[];info=[]
 for g in glist:
  for t in coords:
   p=g,t
   if p==root:continue
   z=construct(p)
   if not checkpair(root,p,rb,z) or not checkpair(p,p,z,z,True):continue
   cand.append(p);info.append(z)
 print('torus',period,'cells',V,'candidates after root',len(cand),flush=True)
 supply=[set() for _ in coords]
 for i,z in enumerate(info):
  for c in z[0]:supply[ix[c]].add(i)
 @functools.lru_cache(maxsize=1000000)
 def good(i,j):return checkpair(cand[i],cand[j],info[i],info[j])
 nodes=0;stop=False;begin=time.monotonic();best=0
 def dfs(rem,avail,chosen):
  nonlocal nodes,stop,best
  nodes+=1;best=max(best,len(chosen))
  if not rem:return chosen
  if nodes>limit or time.monotonic()-begin>seconds:stop=True;return None
  k=min((k for k in range(V) if rem>>k&1),key=lambda k:len(supply[k]&avail));opts=sorted(supply[k]&avail)
  for i in opts:
   if info[i][2]&rem!=info[i][2]:continue
   na={j for j in avail if j!=i and not info[i][2]&info[j][2] and good(min(i,j),max(i,j))}
   r=dfs(rem^info[i][2],na,chosen+[i])
   if r is not None:return r
   if stop:return None
  return None
 r=dfs(((1<<V)-1)^rb[2],set(range(len(cand))),[])
 res={'language_size':len(L),'period':period,'cells':V,'tile_count':V//15,'candidate_poses':len(cand),'nodes':nodes,'best_tile_count':best+1,'search_seconds':round(time.monotonic()-begin,3),'total_seconds':round(time.monotonic()-start,3),'status':'periodic_witness' if r is not None else 'bounded_inconclusive' if stop else 'exhaustive_no_tiling_this_torus'}
 if r is not None:
  ts=[root]+[cand[i] for i in r];zs=[construct(p) for p in ts];assert len(ts)==V//15
  assert collections.Counter(c for z in zs for c in z[0])==collections.Counter(coords)
  assert all(checkpair(p,q,a,b,i==j) for i,(p,a) in enumerate(zip(ts,zs)) for j,(q,b) in enumerate(zip(ts,zs)))
  res['tiles']=ts;res['direct_periodic_replay']=True
 out.write_text(json.dumps(res,indent=2)+'\n');print(res,flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('out',type=P);p.add_argument('--period',nargs=4,type=int,default=[3,3,3,5]);p.add_argument('--nodes',type=int,default=10000);p.add_argument('--seconds',type=int,default=45);p.add_argument('--language',type=P,default=ROOT/'evidence/ariadne-panel-key-pilot/panel-profiles.json');a=p.parse_args();main(tuple(a.period),a.nodes,a.seconds,a.out,a.language)
