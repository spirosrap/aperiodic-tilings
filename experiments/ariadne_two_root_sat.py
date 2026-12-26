#!/usr/bin/env python3
"""Exact bounded two-root-shell CNF for the forced translation contact.
Run a solver externally, then use --model to independently check a SAT witness.
Solver UNSAT alone is not claimed as a certified result.
"""
import argparse,json,pathlib,runpy,hashlib,time
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];m=runpy.run_path(str(ROOT/'experiments/f129_global_bridge_audit.py'))
cells=m['cells'];boundary=m['boundary'];relative=m['relative'];compose=m['compose'];root=m['IDENT'];q=(m['I'],(2,0,0,0));fix=[root,q];language_path=ROOT/'evidence/ariadne-panel-key-pilot/panel-profiles.json'
def poses(data):return {(tuple(g),tuple(t)) for g,t in data}
def legal(a,b,L):return a==b or not cells(a)&cells(b) and (not boundary(a)&cells(b) or relative(a,b) in L)
def data():
 L=poses(json.loads(language_path.read_text())['accepted_poses']);assert L<=poses(json.loads((ROOT/'evidence/ariadne-panel-key-pilot/panel-profiles.json').read_text())['accepted_poses'])
 skin=sorted((boundary(root)|boundary(q))-(cells(root)|cells(q)))
 cand=sorted({compose(x,p) for x in fix for p in L}-set(fix));cand=[p for p in cand if set(skin)&cells(p) and all(legal(p,x,L) for x in fix)]
 assert q in L and not cells(root)&cells(q) and boundary(root)&cells(q)
 return L,skin,cand
def produce(out):
 L,skin,cand=data();out.mkdir(parents=True,exist_ok=True);start=time.monotonic()
 coords=sorted(set().union(*(cells(p)|boundary(p) for p in cand)));ix={x:i for i,x in enumerate(coords)}
 mask=lambda s:sum(1<<ix[c] for c in s)
 cm=[mask(cells(p)) for p in cand];bm=[mask(boundary(p)) for p in cand]
 cover=[[i+1 for i,p in enumerate(cand) if c in cells(p)] for c in skin];body=out/'clauses.tmp';n=0;cnt=0
 with body.open('w') as f:
  for row in cover:f.write(' '.join(map(str,row))+' 0\n');n+=1
  for i,p in enumerate(cand):
   for j in range(i+1,len(cand)):
    if cm[i]&cm[j] or (bm[i]&cm[j] and relative(p,cand[j]) not in L):f.write(f'-{i+1} -{j+1} 0\n');n+=1;cnt+=1
 with (out/'two-root.cnf').open('wb') as f:f.write(f'p cnf {len(cand)} {n}\n'.encode());f.write(body.read_bytes())
 body.unlink();report={'tested_pose':q,'language_sha256':hashlib.sha256(language_path.read_bytes()).hexdigest(),'variables':len(cand),'coverage':len(skin),'conflicts':cnt,'clauses':n,'seconds':round(time.monotonic()-start,3),'cnf_sha256':hashlib.sha256((out/'two-root.cnf').read_bytes()).hexdigest(),'candidates':cand,'skin':skin};(out/'cnf-manifest.json').write_text(json.dumps(report,separators=(',',':'))+'\n');print({k:v for k,v in report.items() if k not in ('candidates','skin')},flush=True)
def check(out,model):
 L,skin,cand=data();lines=model.read_text().splitlines();assert any('s SATISFIABLE'==line for line in lines);sel={int(x) for line in lines if line.startswith('v ') for x in line.split()[1:] if int(x)>0};assert all(1<=i<=len(cand) for i in sel);chosen=fix+[cand[i-1] for i in sorted(sel)];assert all(legal(a,b,L) and legal(b,a,L) for i,a in enumerate(chosen) for b in chosen[i+1:]);assert all(sum(c in cells(p) for p in chosen)==1 for c in skin);(out/'sat-witness.json').write_text(json.dumps({'tiles':chosen,'covered_cells':len(skin),'direct_replay':True,'finite_only':True},indent=2)+'\n');print('Direct exact geometry replay passed:',len(chosen),'tiles')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('out',type=P);p.add_argument('--model',type=P);p.add_argument('--axis',type=int,choices=range(4),default=0);p.add_argument('--orbit',type=int);p.add_argument('--language',type=P);a=p.parse_args();language_path=a.language or language_path;q=(m["I"],tuple(2 if i==a.axis else 0 for i in range(4)))
 if a.orbit is not None:
  r=json.loads((ROOT/'evidence/ariadne-panel-key-pilot/relaxation-orbits.json').read_text())['orbits'][a.orbit];assert not r['known_occurring'];q=tuple(map(tuple,r['representative']))
 fix=[root,q];check(a.out,a.model) if a.model else produce(a.out)
