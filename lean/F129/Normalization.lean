import FrameGroup
set_option warningAsError true
namespace F129.Geometry

theorem relative_reconstruct (a b : Pose) (ha : proper a.g = true) :
    compose a (relative a b) = b := by
  rw [relative, ← pose_assoc a (inverse a) b (goodFrame_of_proper a.g ha),
    right_pose_inverse a ha, pose_left_identity]

theorem relative_self (a : Pose) (ha : proper a.g = true) : relative a a = root :=
  left_pose_inverse a ha

theorem inverse_root : inverse root = root := by decide

theorem relative_root (p : Pose) : relative root p = p := by
  rw [relative,inverse_root,pose_left_identity]

theorem relative_eq_root_iff (a b : Pose) (ha : proper a.g = true) :
    relative a b = root ↔ a = b := by
  constructor
  · intro h
    have e := relative_reconstruct a b ha
    simpa [h,pose_right_identity a (goodFrame_of_proper a.g ha)] using e
  · intro h
    subst b
    exact relative_self a ha

theorem mapped_intersection_iff (p : Pose) (hp : proper p.g = true)
    (xs ys : List Point) :
    (∃ c, c ∈ xs.map (transform p) ∧ c ∈ ys.map (transform p)) ↔
    (∃ c, c ∈ xs ∧ c ∈ ys) := by
  constructor
  · rintro ⟨z,hx,hy⟩
    obtain ⟨x,hx,ex⟩ := List.mem_map.mp hx
    obtain ⟨y,hy,ey⟩ := List.mem_map.mp hy
    have eq := transform_injective p hp x y (ex.trans ey.symm)
    exact ⟨x,hx,eq.symm ▸ hy⟩
  · rintro ⟨c,hx,hy⟩
    exact ⟨transform p c,List.mem_map.mpr ⟨c,hx,rfl⟩,List.mem_map.mpr ⟨c,hy,rfl⟩⟩

theorem cell_normalize (a b : Pose) (ha : proper a.g = true) :
    cells b = (cells (relative a b)).map (transform a) := by
  calc
    cells b = cells (compose a (relative a b)) := congrArg cells (relative_reconstruct a b ha).symm
    _ = (cells (relative a b)).map (transform a) := child_transport a (relative a b) (goodFrame_of_proper a.g ha)
theorem root_cell_normalize (a : Pose) (ha : proper a.g = true) :
    cells a = (cells root).map (transform a) := by
  calc
    cells a = cells (compose a root) := congrArg cells (pose_right_identity a (goodFrame_of_proper a.g ha)).symm
    _ = (cells root).map (transform a) := child_transport a root (goodFrame_of_proper a.g ha)
theorem root_exterior_normalize (a : Pose) (ha : proper a.g = true) :
    exterior a = (exterior root).map (transform a) := by
  calc
    exterior a = exterior (compose a root) := congrArg exterior (pose_right_identity a (goodFrame_of_proper a.g ha)).symm
    _ = (exterior root).map (transform a) := exterior_transport a root (goodFrame_of_proper a.g ha)

theorem overlap_normalize (a b : Pose) (ha : proper a.g = true) :
    overlap a b = overlap root (relative a b) := by
  apply Bool.eq_iff_iff.mpr
  rw [overlap_iff,overlap_iff,root_cell_normalize a ha,cell_normalize a b ha]
  exact mapped_intersection_iff a ha _ _

theorem adjacency_normalize (a b : Pose) (ha : proper a.g = true) :
    adjacent a b = adjacent root (relative a b) := by
  apply Bool.eq_iff_iff.mpr
  rw [adjacent_iff,adjacent_iff,root_exterior_normalize a ha,cell_normalize a b ha]
  exact mapped_intersection_iff a ha _ _

theorem legality_normalize (P : List Pose) (a b : Pose) (ha : proper a.g = true) :
    legal P a b = legal P root (relative a b) := by
  apply Bool.eq_iff_iff.mpr
  rw [legal_iff,legal_iff,relative_root]
  have ho := overlap_normalize a b ha
  have hd := adjacency_normalize a b ha
  rw [← overlap_iff,← overlap_iff,← adjacent_iff,← adjacent_iff,ho,hd]
  have he : a = b ↔ root = relative a b := (relative_eq_root_iff a b ha).symm.trans eq_comm
  exact or_congr he Iff.rfl

#print axioms relative_reconstruct
#print axioms overlap_normalize
#print axioms adjacency_normalize
#print axioms legality_normalize
end F129.Geometry
