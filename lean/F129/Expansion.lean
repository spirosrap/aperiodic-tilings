import FrameGroup
set_option warningAsError true
set_option maxRecDepth 16384
set_option maxHeartbeats 3000000
namespace F129.Geometry

def micro : List Point := grid [-1,1]
def expand (r c : Point) : List Point := micro.map (fun m => (c.scale 2).add ((r.scale 2).add m))
def coarseCell (r x : Point) : Point := ⟨2*((x.x-2*r.x)/4)+1,2*((x.y-2*r.y)/4)+1,
  2*((x.z-2*r.z)/4)+1,2*((x.w-2*r.w)/4)+1⟩

theorem micro_components (m : Point) (hm : m ∈ micro) :
    (m.x = -1 ∨ m.x = 1) ∧ (m.y = -1 ∨ m.y = 1) ∧
    (m.z = -1 ∨ m.z = 1) ∧ (m.w = -1 ∨ m.w = 1) := by
  have h : micro.all (fun x => decide ((x.x = -1 ∨ x.x = 1) ∧ (x.y = -1 ∨ x.y = 1) ∧
    (x.z = -1 ∨ x.z = 1) ∧ (x.w = -1 ∨ x.w = 1))) = true := by decide
  exact of_decide_eq_true (List.all_eq_true.mp h m hm)

theorem coarseCell_odd (r x : Point) : OddPoint (coarseCell r x) := by
  simp only [OddPoint,coarseCell]
  omega

theorem expand_odd (r c x : Point) (hx : x ∈ expand r c) : OddPoint x := by
  obtain ⟨m,hm,rfl⟩ := List.mem_map.mp hx
  obtain ⟨h1,h2,h3,h4⟩ := micro_components m hm
  simp only [OddPoint,Point.add,Point.scale]
  omega

theorem coarse_of_expansion (r c x : Point) (hc : OddPoint c) (hx : x ∈ expand r c) : coarseCell r x = c := by
  obtain ⟨m,hm,rfl⟩ := List.mem_map.mp hx
  obtain ⟨h1,h2,h3,h4⟩ := micro_components m hm
  rcases hc with ⟨hc1,hc2,hc3,hc4⟩
  cases c; cases r; cases m
  simp only [coarseCell,Point.add,Point.scale,Point.mk.injEq] at *
  omega

theorem fine_has_coarse (r x : Point) (hx : OddPoint x) : x ∈ expand r (coarseCell r x) := by
  let m : Point := ⟨x.x-2*r.x-2*(coarseCell r x).x,x.y-2*r.y-2*(coarseCell r x).y,
     x.z-2*r.z-2*(coarseCell r x).z,x.w-2*r.w-2*(coarseCell r x).w⟩
  obtain ⟨h1,h2,h3,h4⟩ := hx
  have hm1 : m.x = -1 ∨ m.x = 1 := by dsimp [m,coarseCell]; omega
  have hm2 : m.y = -1 ∨ m.y = 1 := by dsimp [m,coarseCell]; omega
  have hm3 : m.z = -1 ∨ m.z = 1 := by dsimp [m,coarseCell]; omega
  have hm4 : m.w = -1 ∨ m.w = 1 := by dsimp [m,coarseCell]; omega
  refine List.mem_map.mpr ⟨m,point_mem_grid [-1,1] m ?_ ?_ ?_ ?_,?_⟩
  · simpa using hm1
  · simpa using hm2
  · simpa using hm3
  · simpa using hm4
  · cases x; cases r
    simp only [m,coarseCell,Point.add,Point.scale,Point.mk.injEq]
    omega

theorem micro_invariant_table : properFrames.all (fun g => micro.all (fun m => micro.contains (act g m))) = true := by decide +kernel

theorem micro_invariant (g : Frame) (hg : proper g = true) (m : Point) (hm : m ∈ micro) : act g m ∈ micro :=
  List.contains_iff_mem.mp (List.all_eq_true.mp (List.all_eq_true.mp micro_invariant_table g (proper_mem_frames _ hg)) m hm)

theorem doubledBody_expand_check : coversSame doubledBody (body.flatMap fun c => expand zero c) = true := by decide +kernel
theorem doubledBody_expand (x : Point) : x ∈ doubledBody ↔ ∃ c, c ∈ body ∧ x ∈ expand zero c := by
  rw [covers_iff_of_check _ _ doubledBody_expand_check x,List.mem_flatMap]

#print axioms coarse_of_expansion
#print axioms fine_has_coarse
#print axioms doubledBody_expand
end F129.Geometry
