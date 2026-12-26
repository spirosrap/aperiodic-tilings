#!/usr/bin/env python3
"""Independent actual geometry and RUP proof checker for unmarked parent U.
Reconstruct from the original child table, normalizing actual cell coordinates
without importing the finder. The full 24-conjugate family collapses to 16
geometric support families; check this by direct cell-set equality.
"""
import argparse,hashlib,itertools,json,pathlib,time
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot';I=(1,2,3,4);Z=(0,0,0,0);B=set(itertools.product((1,3),repeat=4))-{(3,)*4};dirs=[tuple(2*s if i==j else 0 for i in range(4)) for j in range(4) for s in (-1,1)]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def act(g,x):return tuple((1 if a>0 else -1)*x[abs(a)-1] for a in g)
def inv(g):return tuple(next((i+1)*(1 if g[i]>0 else -1) for i in range(4) if abs(g[i])==j) for j in range(1,5))
def comp(a,b):return act(a[0],b[0]),add(a[1],act(a[0],b[1]))
def rel(a,b):return act(inv(a[0]),b[0]),act(inv(a[0]),sub(b[1],a[1]))
def cells(p):g,t=p;return frozenset(add(act(g,x),tuple(2*v for v in t)) for x in B)
def skin(c):return frozenset(add(x,d) for x in c for d in dirs)-c
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def make(language):
 L={tuple(map(tuple,p)) for p in json.loads(language.read_text())['accepted_poses']};assert len(L)==1224;P=sorted(L);cs=[cells(p) for p in P];ss=[skin(c) for c in cs];outer=sorted(skin(B));assert len(outer)==61
 table=json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/frame-table.json').read_text());kids=[(I,(1,1,1,1))]
 for v in itertools.product((0,1),repeat=4):
  if all(v):continue
  kids.append((tuple((1-2*b)*(int(j)+1) for b,j in zip(v,table[''.join(map(str,v))])),tuple(4*b for b in v)))
 G=[]
 for g in itertools.permutations(I):
  con=[comp(comp((g,Z),p),(inv(g),Z)) for p in kids];abs_cs=[cells(p) for p in con]
  for a in con:
   gi=inv(a[0]);at=tuple(2*x for x in a[1]);f=frozenset(frozenset(act(gi,sub(x,at)) for x in c) for c in abs_cs);assert frozenset(B) in f and len(f)==16
   if f not in G:G.append(f)
 assert len(G)==16
 hit=[[i+1 for i,c in enumerate(cs) if x in c] for x in outer];conf=[]
 for i,p in enumerate(P):
  for j,q in enumerate(P[i+1:],i+1):
   if cs[i]&cs[j] or (ss[i]&cs[j] and rel(p,q) not in L):conf.append([-i-1,-j-1])
 bad=[[i+1 for i,c in enumerate(cs) if any(c&d and c!=d for d in f)] for f in G];flags=[len(P)+i+1 for i in range(16)];base=hit+conf
 return {'missing':base+bad,'multiple':base+[[-f,-i] for f,b in zip(flags,bad) for i in b]+[[x for x in flags if x!=f] for f in flags]},len(P),len(G)
def verify(cnf,proof,expected,vars):
 raw=[]
 for l in cnf.open():
  a=l.split();
  if not a or a[0]=='c':continue
  if a[0]=='p':assert list(map(int,a[2:]))==[vars,len(expected)];continue
  t=list(map(int,a));assert t[-1]==0;raw.append(t[:-1])
 assert raw==expected
 db={i+1:c for i,c in enumerate(raw)};n=0;deletions=0;hints=0;last=len(db)
 for l in proof.open():
  a=l.split();
  if not a or a[0]=='c':continue
  ident=int(a[0]);assert ident>=last
  if a[1]=='d':
   assert a[-1]=='0'
   for k in map(int,a[2:-1]):assert k in db;del db[k];deletions+=1
   continue
  assert ident>last;last=ident;z=list(map(int,a[1:]));s=z.index(0);c=z[:s];h=z[s+1:-1];assert z[-1]==0 and h and all(0<k<ident for k in h);assign={abs(l):-l for l in c};assert all(-l not in c for l in c);con=False
  for k in h:
   prev=db[k];hints+=1
   if any(assign.get(abs(l))==l for l in prev):continue
   un=[l for l in prev if abs(l) not in assign]
   if not un:con=True;break
   assert len(un)==1,(ident,k);assign[abs(un[0])]=un[0]
  assert con,ident;db[ident]=c;n+=1
  if not c:return {'status':'verified_unsat','clauses':len(raw),'rup_additions':n,'checked_hints':hints,'deletions':deletions,'cnf_sha256':sha(cnf),'lrat_sha256':sha(proof)}
 raise AssertionError('no empty clause')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('path',type=P);p.add_argument('out',type=P);p.add_argument('--language',type=P,default=BASE/'round-0/language.json');a=p.parse_args();start=time.monotonic();f,N,G=make(a.language);r={k:verify(a.path/f'geom-{k}.cnf',a.path/f'geom-{k}.lrat',v,N+(G if k=='multiple' else 0)) for k,v in f.items()};res={'language_sha256':sha(a.language),'geometric_parents':G,'proofs':r,'seconds':round(time.monotonic()-start,3),'scope':'Every complete legal first cover has exactly one compatible geometric parent support family, with compatibility defined by no partial overlap with observed tiles. Presence of all children, coarsening legality, and aperiodicity remain separate.'};a.out.write_text(json.dumps(res,indent=2)+'\n');print(res)
