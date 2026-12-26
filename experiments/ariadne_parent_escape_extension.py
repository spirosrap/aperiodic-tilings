#!/usr/bin/env python3
"""Extend one fixed complete first shell lacking any of 384 conjugate parents.
A SAT result is a finite two-layer witness; UNSAT excludes only this shell.
"""
import argparse,json,pathlib,runpy,hashlib,time,collections
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot';m=runpy.run_path(str(ROOT/'experiments/f129_global_bridge_audit.py'));cells=m['cells'];boundary=m['boundary'];relative=m['relative'];compose=m['compose'];root=m['IDENT']
def pose(p):return tuple(map(tuple,p))
def data():
 L={pose(p) for p in json.loads((BASE/'round-0/language.json').read_text())['accepted_poses']};w=json.loads((BASE/'conjugate-parent/finite-witness.json').read_text());F=[root]+[pose(p) for p in w['neighbors']];
 def legal(a,b):return a==b or not cells(a)&cells(b) and (not boundary(a)&cells(b) or relative(a,b) in L)
 assert all(legal(a,b) for a in F for b in F);target=sorted(set().union(*(boundary(p) for p in F))-set().union(*(cells(p) for p in F)));cand=sorted({compose(p,q) for p in F for q in L}-set(F));ts=set(target);cand=[p for p in cand if cells(p)&ts and all(legal(p,q) for q in F)];return L,F,target,cand,legal
def generate(out):
 L,F,target,cand,legal=data();out.mkdir(parents=True,exist_ok=True);start=time.monotonic();coords=sorted(set().union(*(cells(p)|boundary(p) for p in cand)));ix={x:i for i,x in enumerate(coords)};mask=lambda s:sum(1<<ix[c] for c in s);cm=[mask(cells(p)) for p in cand];bm=[mask(boundary(p)) for p in cand];cover=[[i+1 for i,p in enumerate(cand) if c in cells(p)] for c in target];body=out/'clauses.tmp';n=0;cnt=0
 with body.open('w') as f:
  for row in cover:f.write(' '.join(map(str,row))+' 0\n');n+=1
  for i,p in enumerate(cand):
   for j in range(i+1,len(cand)):
    if cm[i]&cm[j] or (bm[i]&cm[j] and relative(p,cand[j]) not in L):f.write(f'-{i+1} -{j+1} 0\n');n+=1;cnt+=1
 with (out/'extension.cnf').open('wb') as f:f.write(f'p cnf {len(cand)} {n}\n'.encode());f.write(body.read_bytes())
 body.unlink();r={'fixed_tiles':F,'variables':len(cand),'required_cells':len(target),'conflicts':cnt,'clauses':n,'cnf_sha256':hashlib.sha256((out/'extension.cnf').read_bytes()).hexdigest(),'seconds':round(time.monotonic()-start,3)};(out/'manifest.json').write_text(json.dumps(r,indent=2)+'\n');print(r,flush=True)
def check(out,model):
 L,F,target,cand,legal=data();lines=model.read_text().splitlines();assert 's SATISFIABLE' in lines;ids={int(x) for l in lines if l.startswith('v ') for x in l.split()[1:] if int(x)>0};assert all(1<=i<=len(cand) for i in ids);T=F+[cand[i-1] for i in sorted(ids)];assert all(legal(a,b) for a in T for b in T);own=collections.Counter(c for p in T for c in cells(p));assert max(own.values())==1 and all(own[c]==1 for c in target);report={'tiles':T,'covered_cells':len(target),'original_fixed_tiles':len(F),'direct_replay':True,'scope':'finite two-layer extension only, not a full tiling'};(out/'extension-witness.json').write_text(json.dumps(report,indent=2)+'\n');print('Verified extension',len(T),'tiles')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('out',type=P);p.add_argument('--model',type=P);a=p.parse_args();check(a.out,a.model) if a.model else generate(a.out)
