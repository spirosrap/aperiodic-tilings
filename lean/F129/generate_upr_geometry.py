"""Exact U/Pr normalization geometry data and deduplicated root-legality witnesses."""
import argparse,gzip,json,runpy
from pathlib import Path
here=Path(__file__).resolve().parent
m=runpy.run_path(str(here/'u_pr_cnf.py'))
P=m['P'];N=m['N'];legal=m['legal'];relative=m['relative'];compose=m['compose'];cells=m['cells'];boundary=m['boundary'];root=m['root'];families=m['families']
lookup={};records=[]
def cert(a,b):
 r=relative(a,b);v=legal(a,b)
 if r in lookup:
  idx=lookup[r];assert records[idx]['value']==v;return idx
 idx=len(records);lookup[r]=idx
 rec={'pose':r,'value':v}
 if v:
  assert legal(root,r)
  rec['type']='positive'
 else:
  assert not legal(root,r)
  overlap=cells(root)&cells(r)
  if overlap:rec.update(type='overlap',cell=min(overlap))
  else:
   adj=boundary(root)&cells(r);assert adj and r not in P
   rec.update(type='forbidden',cell=min(adj))
 records.append(rec)
 return idx
first=[]
for i in range(N):
 for j in range(i+1,N):
  if not legal(P[i],P[j]):first.append([i+1,j+1,cert(P[i],P[j])])
bad=[];good=[]
for fam in families:
 br=[];gr=[]
 for j,p in enumerate(P):
  for k,c in enumerate(fam):
   if not legal(c,p):br.append([j+1,k,cert(c,p)]);break
  else:gr.append([j+1,[cert(c,p) for c in fam]])
 bad.append(br);good.append(gr)
cross=[]
for k,fam in enumerate(families):
 cr=[]
 if k:
  center=fam[0];R=[compose(center,p) for p in P]
  for i,a in enumerate(P):
   for j,b in enumerate(R):
    if not legal(a,b): cr.append([i+1,j+1,cert(a,b)])
 cross.append(cr)
d={'skin':m['skin'],'coverers':m['coverers'],'first':first,'bad':bad,'good':good,
   'families':families,'cross':cross,'records':records}
def pt(s):return '⟨'+','.join(map(str,s))+'⟩'
def pose(s):return '⟨'+pt(s[0])+','+pt(s[1])+'⟩'
def decl(r):
 return '.'+r['type']+' '+pose(r['pose'])+(' '+pt(r['cell']) if r['type']!='positive' else '')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('out',type=Path);ap.add_argument('--size',type=int,default=64);a=ap.parse_args()
 a.out.mkdir(parents=True,exist_ok=True)
 (a.out/'geometry.json.gz').write_bytes(gzip.compress(json.dumps(d,separators=(',',':')).encode(),mtime=0))
 chunks=[]
 for start in range(0,len(records),a.size):
  k=start//a.size;name=f'GC{k:03d}';b=f'gc{k:03d}';batch=records[start:start+a.size]
  code='''import RootCert
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry
'''+f'def {b} : List RootCert := [\n  '+',\n  '.join(map(decl,batch))+f'''
]
theorem {b}_ok : {b}.all RootCert.check = true := by decide +kernel
def {b}_pick (i : Fin {b}.length) : {{ c : RootCert // c.check = true }} :=
  ⟨{b}[i.val]'i.isLt, List.all_eq_true.mp {b}_ok _ (List.getElem_mem i.isLt)⟩
#print axioms {b}_ok
end F129.Geometry
'''
  (a.out/(name+'.lean')).write_text(code);chunks.append(name)
 summary={'chunks':chunks,'size':a.size,'records':len(records),'positive':sum(r['value'] for r in records),
          'overlap':sum(r['type']=='overlap' for r in records),'forbidden':sum(r['type']=='forbidden' for r in records),
          'first_conflicts':len(first),'role_bad':sum(len(r) for r in bad),'role_good':sum(len(r) for r in good),'cross_conflicts':sum(len(r) for r in cross)}
 (a.out/'manifest.json').write_text(json.dumps(summary,indent=2)+'\n');print({k:v for k,v in summary.items() if k!='chunks'})
