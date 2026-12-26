#!/usr/bin/env python3
"""Independent cell-owner replay of a necessarily extra registered contact.
The generic tangent-coordinate sample is free under signed permutations, so an
odd signed path is an identity of whole profiles, not a sampled equality.
"""
import argparse,collections,itertools,json,pathlib,copy
P=pathlib.Path;ROOT=P(__file__).resolve().parents[1];N=4;I=(1,2,3,4)
body=set(itertools.product((1,3),repeat=N))-{(3,)*N}
dirs=[tuple(2*s if i==j else 0 for i in range(N)) for j in range(N) for s in (-1,1)]
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(k,a):return tuple(k*x for x in a)
def act(g,x):return tuple((1 if c>0 else -1)*x[abs(c)-1] for c in g)
def inverse(g):return tuple(next((i+1)*(1 if g[i]>0 else -1) for i in range(N) if abs(g[i])==j) for j in range(1,N+1))
panels=sorted((c,d) for c in body for d in dirs if plus(c,d) not in body);pidx={p:i for i,p in enumerate(panels)}
def contact(p):
 g,t=p;own={plus(act(g,b),scale(2,t)):b for b in body};assert not own.keys()&body;gi=inverse(g);out=[]
 for i,(c,d) in enumerate(panels):
  x=plus(c,d)
  if x in own:
   b=own[x];nd=act(gi,scale(-1,d));out.append((i,pidx[(b,nd)]))
 return tuple(out)
def tangents(i):return [k for k,d in enumerate(panels[i][1]) if d==0]
def transport(i,j,g,u):
 full=[0]*N
 for k,v in zip(tangents(i),u):full[k]=v
 raw=act(inverse(g),full);assert raw[next(k for k,d in enumerate(panels[j][1]) if d!=0)]==0
 return tuple(raw[k] for k in tangents(j))
def main(out,seed=False):
 a=json.loads((ROOT/'evidence/f129-global-bridge-2026-12-26/atlas-output.json').read_text());lang={(tuple(g),tuple(t)) for g,t in a['closure'][0 if seed else -1]['poses']}
 edges=collections.defaultdict(list)
 for p in sorted(lang):
  for i,j in contact(p):edges[i].append((j,p))
 tr=sum(map(len,edges.values()));assert tr==(490 if seed else 826)
 # Most transparent extra pose: translation by two in one coordinate, same frame.
 extra=(I,(2,0,0,0));assert extra not in lang;extra_contacts=contact(extra);assert extra_contacts
 sample=(1,2,3);records=[]
 for i,j in extra_contacts:
  start=(i,sample,0);target=(j,transport(i,j,extra[0],sample),1);queue=collections.deque([start]);prev={start:None}
  while queue and target not in prev:
   a,u,s=queue.popleft()
   for b,p in edges[a]:
    v=transport(a,b,p[0],u);next=(b,v,1-s)
    if next not in prev:prev[next]=((a,u,s),p);queue.append(next)
  assert target in prev,(i,j)
  steps=[];now=target
  while now!=start:
   earlier,p=prev[now];steps.append({'from':earlier[0],'to':now[0],'pose':p,'u':earlier[1],'v':now[1]});now=earlier
  steps.reverse();records.append({'triple':(i,j,extra[0]),'path':steps,'length':len(steps)})
 def verify(records):
  assert len(records)==len(extra_contacts)
  for (i,j),rec in zip(extra_contacts,records):
   assert tuple(rec['triple'][:2])==(i,j) and tuple(rec['triple'][2])==extra[0];a=i;u=sample;steps=rec['path'];assert len(steps)%2==1
   for s in steps:
    g,t=map(tuple,s['pose']);assert (g,t) in lang;assert s['from']==a and tuple(s['u'])==u and (a,s['to']) in contact((g,t))
    b=s['to'];v=transport(a,b,g,u);assert v==tuple(s['v']);a,u=b,v
   assert a==j and u==transport(i,j,extra[0],sample)
 verify(records)
 bad=copy.deepcopy(records);bad[0]['path'][0]['pose']=(I,(99,99,99,99))
 try:verify(bad)
 except AssertionError:broken=True
 else:broken=False
 assert broken
 result={'model':f'complementary single-valued height profiles on unit flat 3-panels, every one of {len(lang)} input poses admitted','extra_pose':extra,'extra_pose_contacts':len(extra_contacts),'all_contact_paths':records,'path_lengths':[r['length'] for r in records],'verified_original_triples':tr,'broken_source_pose_rejected':broken,'scope':'Necessary extra local pose, not a global tiling or nonexistence result. Each path proves an equality for every tangent coordinate because signed permutations act freely on the generic sample (1,2,3).'}
 out.write_text(json.dumps(result,indent=2)+'\n');print('extra pose',extra,'contacts',len(records),'path lengths',result['path_lengths'],'broken control',broken)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('out',type=P);p.add_argument('--seed',action='store_true');a=p.parse_args();main(a.out,a.seed)
