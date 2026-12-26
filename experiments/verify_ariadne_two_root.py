#!/usr/bin/env python3
"""Independent geometry/positive-RUP verification for the bounded two-root CNF.
Not a Lean proof. Recompute full candidate supply without importing the finder;
check every negative clause is sound, then check every LRAT RUP inference.
"""
import argparse,hashlib,itertools,json,pathlib,time,collections
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];language_path=ROOT/'evidence/ariadne-panel-key-pilot/panel-profiles.json';I=(1,2,3,4);Z=(0,0,0,0);base=(I,Z);other=(I,(2,0,0,0));N=4
body=set(itertools.product((1,3),repeat=N))-{(3,)*N};dirs=[tuple(2*s if i==j else 0 for i in range(N)) for j in range(N) for s in (-1,1)]
def apply(g,x):return tuple((1 if j>0 else -1)*x[abs(j)-1] for j in g)
def inv(g):return tuple(next((i+1)*(1 if g[i]>0 else -1) for i in range(N) if abs(g[i])==j) for j in range(1,N+1))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def comp(a,b):return apply(a[0],b[0]),add(a[1],apply(a[0],b[1]))
def rel(a,b):return apply(inv(a[0]),b[0]),apply(inv(a[0]),tuple(y-x for x,y in zip(a[1],b[1])))
def occupied(p):return {add(apply(p[0],u),tuple(2*t for t in p[1])) for u in body}
def skin(c):return {add(x,d) for x in c for d in dirs}-c
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main(path,out):
 start=time.monotonic();p=language_path;L={(tuple(g),tuple(t)) for g,t in json.loads(p.read_text())['accepted_poses']};assert L<={(tuple(g),tuple(t)) for g,t in json.loads((ROOT/'evidence/ariadne-panel-key-pilot/panel-profiles.json').read_text())['accepted_poses']} and all(rel(q,base) in L for q in L)
 fixed=[base,other];f=[occupied(p) for p in fixed];target=sorted((skin(f[0])|skin(f[1]))-(f[0]|f[1]));assert not f[0]&f[1] and other in L
 candidates=[];cs=[];ss=[]
 # Explicit cell ownership: candidate must be an admitted neighbour of at least
 # one fixed tile, cover one required cell, and be compatible with BOTH roots.
 for q in sorted({comp(a,b) for a in fixed for b in L}-set(fixed)):
  c=occupied(q);s=skin(c)
  if not c.intersection(target):continue
  if any(c & d or (c&skin(d) and rel(a,q) not in L) for a,d in zip(fixed,f)):continue
  candidates.append(q);cs.append(c);ss.append(s)
 data=json.loads((path/'cnf-manifest.json').read_text());assert data.get('language_sha256',sha(language_path))==sha(language_path);assert sha(path/'two-root.cnf')==data['cnf_sha256'];assert candidates==[(tuple(g),tuple(t)) for g,t in data['candidates']];assert target==[tuple(q) for q in data['skin']]
 required=[tuple(i+1 for i,c in enumerate(cs) if t in c) for t in target];db={};cnt=0;conflicts=0
 for line in (path/'two-root.cnf').open():
  q=line.split()
  if not q or q[0]=='c':continue
  if q[0]=='p':assert list(map(int,q[2:]))==[len(candidates),data['clauses']];continue
  vals=tuple(map(int,q));assert vals[-1]==0;cl=vals[:-1];cnt+=1
  if cnt<=len(required):assert cl==required[cnt-1]
  else:
   assert len(cl)==2 and cl[0]<0 and cl[1]<0;i,j=(-q-1 for q in cl);assert 0<=i<j<len(candidates)
   assert cs[i]&cs[j] or (ss[i]&cs[j] and rel(candidates[i],candidates[j]) not in L),(i,j)
   conflicts+=1
  db[cnt]=cl
 assert cnt==data['clauses'] and conflicts==data['conflicts']
 n=0;deletions=0;hintcnt=0;empties=0;last=cnt
 for line in (path/'two-root.lrat').open():
  arr=line.split();
  if not arr or arr[0]=='c':continue
  ident=int(arr[0]);assert ident>=last
  if arr[1]=='d':
   assert arr[-1]=='0'
   for k in map(int,arr[2:-1]):assert k in db,k;del db[k];deletions+=1
   continue
  assert ident>last;last=ident;z=list(map(int,arr[1:]));s=z.index(0);cl=tuple(z[:s]);hints=z[s+1:-1];assert z[-1]==0 and hints and all(k>0 and k<ident for k in hints)
  a={abs(l):-l for l in cl};assert len(a)==len(set(map(abs,cl))) and all(-l not in cl for l in cl)
  contradiction=False
  for k in hints:
   assert k in db;prev=db[k];hintcnt+=1
   if any(a.get(abs(l))==l for l in prev):continue
   un=[l for l in prev if abs(l) not in a]
   if not un:contradiction=True;break
   assert len(un)==1,(ident,k,un)
   a[abs(un[0])]=un[0]
  assert contradiction,ident
  db[ident]=cl;n+=1
  if not cl:empties+=1;break
 assert empties==1
 res={'status':'verified_unsat_by_independent_geometry_and_RUP','required_cells':len(target),'candidate_poses':len(candidates),'clauses':cnt,'conflicts':conflicts,'rup_additions':n,'deletions':deletions,'checked_hints':hintcnt,'empty_clause':True,'seconds':round(time.monotonic()-start,3),'cnf_sha256':sha(path/'two-root.cnf'),'lrat_sha256':sha(path/'two-root.lrat'),'tested_pose':other,'language_sha256':sha(language_path),'language_size':len(L),'scope':'The tested relative contact cannot have both fixed tiles fully surrounded in a registered tiling with the stated panel relaxation. One excluded contact only; not all 1767 extras or continuous geometry. Independent Python certificate replay, not Lean.'}
 out.write_text(json.dumps(res,indent=2)+'\n');print(res)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('path',type=P);ap.add_argument('out',type=P);ap.add_argument('--axis',type=int,choices=range(4),default=0);ap.add_argument('--orbit',type=int);ap.add_argument('--language',type=P);a=ap.parse_args();language_path=a.language or language_path;other=(I,tuple(2 if i==a.axis else 0 for i in range(4)))
 if a.orbit is not None:
  r=json.loads((ROOT/'evidence/ariadne-panel-key-pilot/relaxation-orbits.json').read_text())['orbits'][a.orbit];assert not r['known_occurring'];other=tuple(map(tuple,r['representative']))
 main(a.path,a.out)
