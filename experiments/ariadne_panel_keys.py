#!/usr/bin/env python3
"""Registered panel-height feasibility audit (not continuous Euclidean realization).
Enumerate signed frames and all unit-panel contacts by exact doubled centres.
Force complementary height profiles on every prescribed contact. On one free
orbit of tangential signed permutations, signed-component closure gives the
maximally discriminating possible profiles. No solver, no orientation-table scan.
"""
import argparse,collections, itertools, json, re, zipfile, pathlib, hashlib
P=pathlib.Path; ROOT=P(__file__).resolve().parents[1]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def act(g,x):return tuple((1 if a>0 else -1)*x[abs(a)-1] for a in g)
def inv(g):
 h=[0]*len(g)
 for i,a in enumerate(g):h[abs(a)-1]=(i+1)*(1 if a>0 else -1)
 return tuple(h)
def parity(g):return (sum(a<0 for a in g)+sum(abs(a)>abs(b) for i,a in enumerate(g) for b in g[i+1:]))%2
def frames(n):return [tuple(a*s for a,s in zip(p,sg)) for p in itertools.permutations(range(1,n+1)) for sg in itertools.product((-1,1),repeat=n)]
def normal_axis(d):return next(i for i,a in enumerate(d) if a)
def enumerate_geometry(n):
 body=set(itertools.product((1,3),repeat=n))-{(3,)*n}; dirs=[tuple(2*s if i==j else 0 for i in range(n)) for j in range(n) for s in (-1,1)]
 panels=sorted((x,d) for x in body for d in dirs if add(x,d) not in body)
 ctr=[add(x,tuple(v//2 for v in d)) for x,d in panels]
 bynormal=collections.defaultdict(list)
 for i,(_,d) in enumerate(panels):bynormal[d].append(i)
 allposes={};
 for g in frames(n):
  gb=[act(g,x) for x in body]; gc=[act(g,x) for x in ctr]; gd=[act(g,d) for _,d in panels]; candidate=collections.defaultdict(list)
  for j,nd in enumerate(gd):
   for i in bynormal[neg(nd)]:
    delta=add(ctr[i],neg(gc[j]));
    if any(v%2 for v in delta):continue
    candidate[delta].append((i,j,g))
  for delta,tr in candidate.items():
   if any(add(x,delta) in body for x in gb):continue
   p=(g,tuple(v//2 for v in delta));allposes[p]=tuple(tr)
 return panels,allposes

def profiles(n,panels,allowed):
 # A sample with nonzero distinct absolute coordinates has a free B_(n-1) orbit.
 orbit=sorted({act(g,tuple(range(1,n))) for g in frames(n-1)});ix={u:i for i,u in enumerate(orbit)};m=len(orbit)
 tangents=[[k for k in range(n) if k!=normal_axis(d)] for _,d in panels]
 maps={}
 def tangmap(i,j,g):
  key=(normal_axis(panels[i][1]),normal_axis(panels[j][1]),g)
  if key not in maps:
   a=tuple((1 if g[k]>0 else -1)*(tangents[j].index(abs(g[k])-1)+1) for k in tangents[i]); ai=inv(a)
   maps[key]=tuple(ix[act(ai,u)] for u in orbit)
  return maps[key]
 adj=[[] for _ in range(len(panels)*m)]
 for i,j,g in sorted(allowed):
  for k,l in enumerate(tangmap(i,j,g)):
   u=i*m+k;v=j*m+l;adj[u].append(v);adj[v].append(u)
 labels=[0]*len(adj); seen=set(); groups=0;zero_groups=0; sizes=[]; zero=[]
 for u in range(len(adj)):
  if u in seen:continue
  q=[u];sign={u:1};odd=False
  for a in q:
   for b in adj[a]:
    desired=-sign[a]
    if b not in sign:sign[b]=desired;q.append(b)
    elif sign[b]!=desired:odd=True
  seen.update(sign);groups+=1;sizes.append(len(q))
  if odd:zero_groups+=1;zero.extend(q)
  else:
   for k,v in sign.items():labels[k]=groups*v
 table=[labels[i*m:(i+1)*m] for i in range(len(panels))]
 def match(tr):
  i,j,g=tr;return all(table[i][k]==-table[j][l] for k,l in enumerate(tangmap(i,j,g)))
 return orbit,table,match,{'orbit_size':m,'sample_sites':len(labels),'signed_components':groups,'zero_components':zero_groups,'zero_sites':len(zero),'zero_panels':[i for i,t in enumerate(table) if not any(t)],'component_sizes':collections.Counter(sizes)}

def check(n,lang,expected_poses=None,expected_triples=None):
 panels,poses=enumerate_geometry(n);assert lang<=poses.keys();assert all(not parity(g) for g,t in lang)
 language={tr for p in lang for tr in poses[p]};
 if expected_poses is not None: assert len(poses)==expected_poses,(n,len(poses))
 if expected_triples is not None:assert len(language)==expected_triples,(n,len(language))
 # A triple determines a unique pose; independently check the original C2 recovery.
 alltri={tr for ts in poses.values() for tr in ts};assert len(alltri)==sum(map(len,poses.values()))
 direct={p for p,ts in poses.items() if all(tr in language for tr in ts)};assert direct==lang
 orbit,table,match,stats=profiles(n,panels,language)
 closure={tr for tr in alltri if match(tr)};assert language<=closure
 accepted={p for p,ts in poses.items() if all(tr in closure for tr in ts)};assert lang<=accepted
 extras=accepted-lang
 # Break one enforced complementary equality at a sample point and verify that it rejects its prescribed contact.
 tr=next(tr for tr in sorted(language) if any(table[tr[0]]));i,j,g=tr
 if i==j:
  # Prefer distinct panels so changing the first cannot cancel on the second.
  tr=next(tr for tr in sorted(language) if tr[0]!=tr[1] and any(table[tr[0]]));i,j,g=tr
 orig=table[i][0];assert match(tr);table[i][0]=max(abs(v) for t in table for v in t)+1;assert not match(tr);table[i][0]=orig;assert match(tr)
 report={'dimension':n,'panels':len(panels),'signed_touching_poses':len(poses),'proper_touching_poses':sum(not parity(g) for g,t in poses),'all_directed_triples':len(alltri),'input_poses':len(lang),'input_triples':len(language),'direct_C2_exact':direct==lang,'forced_compatible_triples':len(closure),'extra_triples':len(closure-language),'extra_proper_triples':sum(not parity(g) for i,j,g in closure-language),'extra_reflected_triples':sum(parity(g) for i,j,g in closure-language),'accepted_poses':len(accepted),'extra_proper_poses':sum(not parity(g) for g,t in extras),'extra_reflected_poses':sum(parity(g) for g,t in extras),'missing_poses':len(lang-accepted),'signed_profiles':stats,'broken_profile_control':{'triple':tr,'rejected':True},'extra_pose_examples':{str(s):[{'pose':p,'triples':poses[p]} for p in sorted(extras) if parity(p[0])==s][:3] for s in (0,1)},'extra_triple_examples':sorted(closure-language)[:12]}
 return report,{'panels':panels,'tangent_orbit':orbit,'signed_height_labels':table,'forced_compatible_triples':sorted(closure),'accepted_poses':sorted(accepted),'allowed_triples':sorted(language),'extra_poses':sorted(extras)}

def read3():
 with zipfile.ZipFile(ROOT/'evidence/skydive-final-2026-12-26/C2-portable.zip') as z:s=z.read('inputs/K/paper/poses44.txt').decode()
 out=set()
 for line in s.splitlines():
  m=re.search(r't=\((.*?)\) g=\((.*?)\)',line)
  if not m:continue
  t=tuple(map(int,m[1].split(',')));g=tuple((1 if a=='+' else -1)*('xyz'.index(b)+1) for a,b in re.findall(r'([+-])([xyz])',m[2]));out.add((g,t))
 assert len(out)==44;return out
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=P);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 src=ROOT/'evidence/f129-global-bridge-2026-12-26/atlas-output.json';d=json.loads(src.read_text());lang={(tuple(g),tuple(t)) for g,t in d['closure'][-1]['poses']};assert len(lang)==129
 controls,control_data=check(3,read3(),2388,135);print('3D',json.dumps(controls,default=dict),flush=True)
 result,data=check(4,lang,80496,826);print('4D',json.dumps(result,default=dict),flush=True)
 p0={(tuple(g),tuple(t)) for g,t in d['closure'][0]['poses']};assert len(p0)==80 and p0<=lang
 seed,seed_data=check(4,p0,80496,490);assert seed_data['forced_compatible_triples']==data['forced_compatible_triples'] and seed_data['accepted_poses']==data['accepted_poses']
 print('4D P0',json.dumps({k:seed[k] for k in ('input_poses','input_triples','forced_compatible_triples','accepted_poses','extra_proper_poses','extra_reflected_poses') }),flush=True)
 (a.out/'report.json').write_text(json.dumps({'input_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'control':controls,'ariadne':result,'hierarchy_seed_80':seed,'seed_closure_equals_full_closure':True},indent=2)+'\n')
 (a.out/'panel-profiles.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
