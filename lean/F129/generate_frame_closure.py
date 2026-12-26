"""Generate memory-bounded signed frame closure proof rows."""
from itertools import product
from pathlib import Path
import argparse
p=argparse.ArgumentParser();p.add_argument('out',type=Path);a=p.parse_args();o=a.out;o.mkdir(parents=True,exist_ok=True)
f=[v for v in product([1,2,3,4,-1,-2,-3,-4],repeat=4) if len({abs(x) for x in v})==4 and (sum(abs(v[i])>abs(v[j]) for i in range(4) for j in range(i+1,4))+sum(x<0 for x in v))%2==0]
assert len(f)==192
fmt=lambda v:'⟨'+','.join(map(str,v))+'⟩'
pre='set_option warningAsError true\nset_option maxRecDepth 16384\nset_option maxHeartbeats 0\nnamespace F129.Geometry\n'
(o/'FrameClosureData.lean').write_text('import FrameGroup\n'+pre+'def fastFrames : List Frame := ['+','.join(map(fmt,f))+']\ntheorem fastFrames_eq : fastFrames = properFrames := by decide +kernel\n#print axioms fastFrames_eq\nend F129.Geometry\n')
names=[]
for k in range(0,192,8):
 name=f'FC{k//8:02d}';b=name.lower();names.append(name)
 (o/(name+'.lean')).write_text('import FrameClosureData\n'+pre+f'def {b} : List Frame := ['+','.join(map(fmt,f[k:k+8]))+f']\ntheorem {b}_ok : {b}.all (fun g => fastFrames.all (fun h => proper (act g h))) = true := by decide +kernel\n#print axioms {b}_ok\nend F129.Geometry\n')
text='\n'.join(f'import {n}' for n in names)+'\n'+pre+'def frameBlocks : List (List Frame) := ['+','.join(n.lower() for n in names)+']\ntheorem frameBlocks_eq : frameBlocks.flatten = fastFrames := by decide\ntheorem frameBlocks_ok : ∀ b, b ∈ frameBlocks → b.all (fun g => fastFrames.all (fun h => proper (act g h))) = true := by\n  intro b hb\n  simp only [frameBlocks,List.mem_cons,List.not_mem_nil,or_false] at hb\n  rcases hb with '+'|'.join(['rfl']*len(names))+'\n'+''.join(f'  · exact {n.lower()}_ok\n' for n in names)
text+='''theorem compose_proper (p q : Pose) (hp : proper p.g = true) (hq : proper q.g = true) : proper (compose p q).g = true := by
  have h := proper_mem_frames _ hp
  rw [← fastFrames_eq,← frameBlocks_eq] at h
  obtain ⟨b,hb,hg⟩ := List.mem_flatten.mp h
  exact List.all_eq_true.mp (List.all_eq_true.mp (frameBlocks_ok b hb) p.g hg) q.g
    (fastFrames_eq.symm ▸ proper_mem_frames _ hq)
#print axioms compose_proper
end F129.Geometry
''';(o/'FrameClosure.lean').write_text(text)
