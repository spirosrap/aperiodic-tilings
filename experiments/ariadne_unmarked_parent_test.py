#!/usr/bin/env python3
"""Geometric parent recognition in the reduced registered language.
Forget child frame labels only when checking candidate parent shape. A root
neighbour is incompatible if it partially overlaps a proposed child's support.
Test zero and two compatible distinct *geometric* parents with exact first-shell CNF.
"""
import argparse,json,pathlib,itertools,runpy,hashlib,time,collections
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];m=runpy.run_path(str(ROOT/'experiments/ariadne_conjugate_parent_test.py'));cells=m['cells'];root=m['root']
def make(language):
 L,poses,skin,families,legal=m['make'](language);groups={}
 for f,orig in families.items():
  geom=tuple(sorted(tuple(sorted(cells(p))) for p in f));groups.setdefault(geom,[]).extend(orig)
 assert len(groups)==16
 G=[tuple(frozenset(c) for c in geom) for geom in groups];bad=[]
 for f in G:bad.append([i+1 for i,p in enumerate(poses) if any(cells(p)&c and cells(p)!=c for c in f)])
 return L,poses,skin,G,bad,legal

def generate(out,language):
 L,poses,skin,G,bad,legal=make(language);out.mkdir(parents=True,exist_ok=True);start=time.monotonic();cover=[[i+1 for i,p in enumerate(poses) if c in cells(p)] for c in skin];clashes=[]
 for i,p in enumerate(poses):
  for j,q in enumerate(poses[i+1:],i+1):
   if not legal(p,q):clashes.append([-i-1,-j-1])
 N=len(poses);flags=[N+i+1 for i in range(len(G))];F0=cover+clashes+bad;Fm=cover+clashes+[[-flag,-i] for flag,r in zip(flags,bad) for i in r]+[[f for f in flags if f!=x] for x in flags]
 result={'input_language_sha256':hashlib.sha256(language.read_bytes()).hexdigest(),'geometric_parents':len(G),'variables':N,'coverage':len(cover),'conflicts':len(clashes),'missing_clauses':len(F0),'multiple_clauses':len(Fm),'seconds':round(time.monotonic()-start,2)}
 for name,clauses,v in [('geom-missing',F0,N),('geom-multiple',Fm,N+16)]:
  p=out/(name+'.cnf');p.write_text(f'p cnf {v} {len(clauses)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in clauses));result[name+'_sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
 (out/'manifest.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
def check(out,language,model,case):
 L,poses,skin,G,bad,legal=make(language);lines=model.read_text().splitlines();assert 's SATISFIABLE' in lines;ids={int(x) for l in lines if l.startswith('v ') for x in l.split()[1:] if 0<int(x)<=len(poses)};neigh=[poses[i-1] for i in sorted(ids)];assert all(legal(a,b) and legal(b,a) for i,a in enumerate(neigh) for b in neigh[i+1:]);assert all(sum(c in cells(p) for p in neigh)==1 for c in skin);valid=[k for k,b in enumerate(bad) if not ids.intersection(b)];assert (not valid if case=='missing' else len(valid)>=2),valid
 report={'case':case,'neighbors':neigh,'compatible_geometric_parents':valid,'scope':'Finite first-shell witness only.'};(out/(case+'-witness.json')).write_text(json.dumps(report,indent=2)+'\n');print('verified',case,'neighbors',len(neigh),'compatible choices',valid)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('out',type=P);p.add_argument('--language',type=P,default=ROOT/'evidence/ariadne-panel-key-pilot/round-0/language.json');p.add_argument('--model',type=P);p.add_argument('--case',choices=['missing','multiple']);a=p.parse_args();check(a.out,a.language,a.model,a.case) if a.model else generate(a.out,a.language)
