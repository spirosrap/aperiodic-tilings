"""Generate kernel-checkable reverse-witness chunks and exact coverage rows.
Only input is the explicit F129 records and frame table. No Lean proof is
claimed until every chunk, row, and final join actually compiles.
"""
import argparse,gzip,itertools,json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from experiments.f129_global_bridge_audit import compose,inverse
root=Path(__file__).resolve().parent
def tuple_pose(s):return tuple(map(tuple,s))
def pt(s):return '⟨'+','.join(map(str,s))+'⟩'
def pose(s):return '⟨'+pt(s[0])+','+pt(s[1])+'⟩'
def main():
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--size',type=int,default=64);a=p.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    d=json.loads(gzip.decompress((root/'reverse/candidates.json.gz').read_bytes()))
    e=root.parents[1]/'evidence'/'f129-global-bridge-2026-12-26'
    table=json.loads((e/'frame-table.json').read_text())
    atlas=json.loads((e/'atlas-output.json').read_text())
    kids=[((1,2,3,4),(1,1,1,1))]
    for v in itertools.product((0,1),repeat=4):
        if all(v):continue
        kids.append((tuple((1-2*b)*(int(a)+1) for a,b in zip(table[''.join(map(str,v))],v)),tuple(4*b for b in v)))
    lang=[tuple_pose(s) for s in atlas['closure'][-1]['poses']]
    records=d['records']; index={tuple_pose(r['pose']):i for i,r in enumerate(records)}
    assert len(records)==len(index)==8579
    def cert(r):
        if r['type']=='accepted':return '.accepted '+pose(r['pose'])
        return ('.overlapped ' if r['type']=='overlap' else '.forbidden ')+pose(r['pose'])+' '+pose(kids[r['left']])+' '+pose(kids[r['right']])+' '+pt(r['cell'] if r['type']=='overlap' else r['right_cell'])
    blocks=[]
    for i in range(0,len(records),a.size):
        k=i//a.size; name=f'RC{k:03d}';cs=f'rc{k:03d}'
        batch=records[i:i+a.size]
        code='''import ReverseRowBase
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry
'''+f'def {cs} : List ReverseCert := [\n  '+',\n  '.join(cert(r) for r in batch)+f'''
]
theorem {cs}_ok : {cs}.all ReverseCert.check = true := by decide +kernel
def {cs}_pick (i : Fin {cs}.length) : CheckedReverse :=
  ⟨{cs}[i.val]'i.isLt, List.all_eq_true.mp {cs}_ok _ (List.getElem_mem i.isLt)⟩
#print axioms {cs}_ok
end F129.Geometry
'''
        (a.out/(name+'.lean')).write_text(code);blocks.append(name)
    rows=[]
    for i,x in enumerate(kids):
      for j,y in enumerate(kids):
        inds=[index[compose(compose(x,r),inverse(y))] for r in lang]
        assert len(inds)==129
        name=f'RR{i:02d}_{j:02d}';rn=f'rr{i:02d}_{j:02d}'
        refs=sorted({k//a.size for k in inds})
        code=''.join(f'import RC{k:03d}\n' for k in refs)+'''set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry
'''+f'def {rn} : List CheckedReverse := [\n  '+',\n  '.join(f'rc{k//a.size:03d}_pick ⟨{k%a.size}, by decide⟩' for k in inds)+f'''
]
theorem {rn}_eq : {rn}.map (fun c => c.val.pose) =
    pstar.map (fun s => compose (compose children[{i}]! s) (inverse children[{j}]!)) := by decide +kernel
theorem {rn}_sound (r : Pose) (hr : r ∈ pstar)
    (h : ParentAdmitted (compose (compose children[{i}]! r) (inverse children[{j}]!))) :
    GoodParent (compose (compose children[{i}]! r) (inverse children[{j}]!)) :=
  checked_row_sound {rn} children[{i}]! children[{j}]! r {rn}_eq hr h
#print axioms {rn}_eq
#print axioms {rn}_sound
end F129.Geometry
'''
        (a.out/(name+'.lean')).write_text(code);rows.append(name)
    cases=" | ".join(["rfl"]*16)
    top="".join(f"import {name}\n" for name in rows)+f"""set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry
theorem all_reverse_rows (a b r : Pose) (ha : a ∈ children) (hb : b ∈ children)
    (hr : r ∈ pstar) (h : ParentAdmitted (compose (compose a r) (inverse b))) :
    GoodParent (compose (compose a r) (inverse b)) := by
  simp only [children, List.mem_cons, List.not_mem_nil, or_false] at ha hb
  rcases ha with {cases} <;> rcases hb with {cases}
"""
    top+="".join(f"  · exact rr{i:02d}_{j:02d}_sound r hr h\n" for i in range(16) for j in range(16))
    top+="""theorem reverse_C1 (q : Pose) (h : ParentAdmitted q) : GoodParent q := by
  obtain ⟨a,ha,b,hb,r,hr,he⟩ := admitted_has_seed q h
  have eq := reconstruct_concrete a b q r ha hb h.1 he
  rw [eq] at h ⊢
  exact all_reverse_rows a b r ha hb hr h
#print axioms all_reverse_rows
#print axioms reverse_C1
end F129.Geometry
"""
    (a.out/'ReverseAll.lean').write_text(top)
    manifest={'chunks':blocks,'rows':rows,'aggregate':'ReverseAll','records':len(records),'raw':len(kids)**2*len(lang),'size':a.size}
    (a.out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('Generated',len(blocks),'witness chunks and',len(rows),'coverage rows.')
if __name__=='__main__':main()
