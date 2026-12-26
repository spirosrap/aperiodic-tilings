#!/usr/bin/env python3
"""Exact local test: does every complete first shell in L1 admit at least one
compatible parent from all coordinate-conjugate F129 substitutions?
SAT = a finite first-shell counterexample only; UNSAT requires proof replay.
"""
import argparse,json,pathlib,itertools,runpy,hashlib,time,collections
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];m=runpy.run_path(str(ROOT/'lean/F129/u_pr_cnf.py'));kids=m['kids'];cells=m['cells'];boundary=m['boundary'];comp=m['compose'];rel=m['relative'];inv=m['inverse'];root=m['root'];I=root[0];Z=root[1]
def pose(p):return tuple(map(tuple,p))
def make(language):
 L={pose(p) for p in json.loads(language.read_text())['accepted_poses']};assert len(L)==1224;P=sorted(L);skin=sorted(boundary(root));assert len(skin)==61
 def legal(a,b):return a==b or not cells(a)&cells(b) and (not boundary(a)&cells(b) or rel(a,b) in L)
 families={}
 for g in itertools.permutations(I):
  k=(g,Z);conj=[comp(comp(k,c),inv(k)) for c in kids]
  for i,a in enumerate(conj):
   f=tuple(sorted(rel(a,b) for b in conj));assert len(f)==16 and root in f;assert all(legal(a,b) for a in f for b in f);families.setdefault(f,[]).append((g,i))
 return L,P,skin,families,legal

def generate(out,language):
 L,P,skin,families,legal=make(language);out.mkdir(parents=True,exist_ok=True);start=time.monotonic();cover=[[i+1 for i,p in enumerate(P) if c in cells(p)] for c in skin];clashes=[]
 for i,p in enumerate(P):
  for j,q in enumerate(P[i+1:],i+1):
   if not legal(p,q):clashes.append([-i-1,-j-1])
 # Cache compatibility of each distinct normalized family-child pose with every possible neighbour.
 unique=sorted({a for f in families for a in f});block={a:{i+1 for i,q in enumerate(P) if not legal(a,q)} for a in unique};bad=[sorted(set().union(*(block[a] for a in f))) for f in families];clauses=cover+clashes+bad
 cnf=out/'parent-missing.cnf';cnf.write_text(f'p cnf {len(P)} {len(clauses)}\n'+''.join(' '.join(map(str,c))+' 0\n' for c in clauses));report={'input_language_sha256':hashlib.sha256(language.read_bytes()).hexdigest(),'variables':len(P),'coverage':len(cover),'conflicts':len(clashes),'families':len(families),'role_instances':sum(map(len,families.values())),'distinct_family_children':len(unique),'clauses':len(clauses),'cnf_sha256':hashlib.sha256(cnf.read_bytes()).hexdigest(),'seconds':round(time.monotonic()-start,2)};(out/'manifest.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)

def check(out,language,model):
 L,P,skin,families,legal=make(language);lines=model.read_text().splitlines();assert 's SATISFIABLE' in lines;ids={int(x) for l in lines if l.startswith('v ') for x in l.split()[1:] if int(x)>0};assert all(1<=i<=len(P) for i in ids);neighbors=[P[i-1] for i in sorted(ids)];assert all(legal(a,b) and legal(b,a) for i,a in enumerate(neighbors) for b in neighbors[i+1:]);assert all(sum(c in cells(p) for p in neighbors)==1 for c in skin);w=[]
 for f,orig in families.items():
  a,b=next((a,b) for a in f for b in neighbors if not legal(a,b));w.append({'family_sources':orig,'child':a,'obstructing_neighbor':b})
 report={'status':'verified_finite_first_shell_without_compatible_conjugate_parent','neighbors':neighbors,'blocking_witnesses':w,'families':len(families),'scope':'Complete first-shell counterexample to the particular compatible-parent criterion. Not a global tiling, periodicity, or impossibility of another hierarchy.'};(out/'finite-witness.json').write_text(json.dumps(report,indent=2)+'\n');print('Verified',len(neighbors),'neighbors obstruct all',len(families),'conjugate role families')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=P);ap.add_argument('--language',type=P,default=ROOT/'evidence/ariadne-panel-key-pilot/round-0/language.json');ap.add_argument('--model',type=P);a=ap.parse_args();check(a.out,a.language,a.model) if a.model else generate(a.out,a.language)
