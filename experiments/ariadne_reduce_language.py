#!/usr/bin/env python3
"""Sound local-language pruning from checked full-coverage obstructions.
The stage manifest records checked orbit exclusions; survivors are not tilings.
Reuse previous local SAT witnesses only after checked against reduced language.
"""
import argparse,json,pathlib,hashlib,gzip,runpy,collections,itertools
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];BASE=ROOT/'evidence/ariadne-panel-key-pilot'
m=runpy.run_path(str(ROOT/'experiments/f129_global_bridge_audit.py'));cells=m['cells'];boundary=m['boundary'];relative=m['relative'];compose=m['compose'];inverse=m['inverse'];root=m['IDENT'];I=m['I'];Z=m['Z'];
def pose(p):return tuple(map(tuple,p))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read_prev(d,i):
 row=d/f'orbit-{i:02d}';rec=json.loads((row/'receipt.json').read_text());assert rec['orbit']==i;return rec,row

def verify_receipt(row,language):
 c=json.loads((row/'check.json').read_text());mf=json.loads((row/'cnf-manifest.json').read_text());assert c['status']=='verified_unsat_by_independent_geometry_and_RUP' and c['empty_clause'];assert c['cnf_sha256']==mf['cnf_sha256'];assert hashlib.sha256(gzip.decompress((row/'two-root.lrat.gz').read_bytes())).hexdigest()==c['lrat_sha256'];assert c.get('language_sha256',sha(language))==sha(language);return c

def witness_valid(row,L,p):
 w=json.loads((row/'sat-witness.json').read_text());tiles=list(map(pose,w['tiles']));assert root in tiles and p in tiles;own=collections.Counter(c for t in tiles for c in cells(t));assert max(own.values())==1;req=(boundary(root)|boundary(p))-(cells(root)|cells(p));assert all(own[x]==1 for x in req)
 for i,a in enumerate(tiles):
  for b in tiles[i+1:]:
   if boundary(a)&cells(b) and (relative(a,b) not in L or relative(b,a) not in L):return False
 return True

def main(out,initial,stage):
 out.mkdir(parents=True,exist_ok=True);S=json.loads((BASE/'relaxation-orbits.json').read_text())['orbits'];allL={pose(p) for p in json.loads(initial.read_text())['accepted_poses']};L=set(allL);unknown=[o for o in S if not o['known_occurring'] and pose(o['representative']) in L];exclude=[];rows={};inconclusive=[]
 if stage==0:
  # The positive axis0 proof closes orbit66 by independently verified conjugation and inversion.
  row=BASE/'axis-certificates/axis-0';c=json.loads((BASE/'two-root-rup-check.json').read_text());mf=json.loads((row/'cnf-manifest.json').read_text());assert c['cnf_sha256']==mf['cnf_sha256'] and c['empty_clause'];assert hashlib.sha256(gzip.decompress((row/'two-root.lrat.gz').read_bytes())).hexdigest()==c['lrat_sha256'];assert [list(I),[2,0,0,0]] in S[66]['members'];exclude.append(66);rows[66]=str(row.relative_to(BASE))
  for o in unknown:
   i=o['id'];
   if i==66:continue
   d=BASE/'orbit-pilot' if (BASE/'orbit-pilot'/f'orbit-{i:02d}'/'receipt.json').exists() else BASE/'orbit-remaining';r,row=read_prev(d,i);rows[i]=str(row.relative_to(BASE));
   if r['status']=='verified_unsat':verify_receipt(row,initial);exclude.append(i)
   elif r['status']!='finite_sat':inconclusive.append(i)
 else:
  d=BASE/f'round-{stage}'/'results'
  old=json.loads((BASE/f'round-{stage-1}'/'stage.json').read_text());rows={int(k):v for k,v in old['witness_rows'].items()}
  for i in old['retest']:
   r,row=read_prev(d,i);rows[i]=str(row.relative_to(BASE));
   if r['status']=='verified_unsat':verify_receipt(row,initial);exclude.append(i)
   elif r['status']!='finite_sat':inconclusive.append(i)
 for i in exclude:L-={pose(p) for p in S[i]['members']}
 assert all(inverse(p) in L for p in L)
 for g in itertools.permutations(I):assert {compose(compose((g,Z),p),inverse((g,Z))) for p in L}==L
 assert all({pose(p) for p in o['members']}<=L for o in S if o['known_occurring'])
 still=[o for o in unknown if o['id'] not in exclude];retest=[];reuse=[]
 for o in still:
  i=o['id'];row=BASE/rows[i]
  if (row/'sat-witness.json').exists() and witness_valid(row,L,pose(o['representative'])):reuse.append(i)
  else:retest.append(i)
 data={'input_language_sha256':sha(initial),'stage':stage,'accepted_poses':sorted(L)};(out/'language.json').write_text(json.dumps(data,separators=(',',':'))+'\n');report={'stage':stage,'input_language_sha256':sha(initial),'output_language_sha256':sha(out/'language.json'),'input_poses':len(allL),'excluded_orbits':exclude,'excluded_poses':len(allL)-len(L),'output_poses':len(L),'known_occurring':470,'reused_finite_witnesses':reuse,'retest':retest,'inconclusive':inconclusive,'witness_rows':rows,'scope':'Only orbits with independently checked no-two-root cover removed. Retained local witnesses do not prove global extension or existence of a periodic tiling.'};(out/'stage.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k!='witness_rows'})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=P);ap.add_argument('--initial',type=P,default=BASE/'panel-profiles.json');ap.add_argument('--stage',type=int,default=0);a=ap.parse_args();main(a.out,a.initial,a.stage)
