import RegisteredModel
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry

def rowValues : List Int := [1,2,3,4,-1,-2,-3,-4]
def properFrames : List Frame := (grid rowValues).filter proper

theorem goodRow_mem (v : Int) (h : GoodRow v) : v ∈ rowValues := by
  rcases h with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide

theorem point_mem_grid (xs : List Int) (p : Point)
    (hx : p.x ∈ xs) (hy : p.y ∈ xs) (hz : p.z ∈ xs) (hw : p.w ∈ xs) :
    p ∈ grid xs := by
  unfold grid
  exact List.mem_flatMap.mpr ⟨p.x,hx,List.mem_flatMap.mpr ⟨p.y,hy,
    List.mem_flatMap.mpr ⟨p.z,hz,List.mem_map.mpr ⟨p.w,hw,by cases p; rfl⟩⟩⟩⟩

theorem proper_mem_frames (g : Frame) (hg : proper g = true) : g ∈ properFrames := by
  obtain ⟨a,b,c,d⟩ := goodFrame_of_proper g hg
  exact List.mem_filter.mpr ⟨point_mem_grid rowValues g (goodRow_mem _ a)
    (goodRow_mem _ b) (goodRow_mem _ c) (goodRow_mem _ d),hg⟩

theorem frames_count : properFrames.length = 192 := by decide +kernel
theorem proper_inverse_table : properFrames.all (fun g => proper (inverseFrame g) &&
    act g (inverseFrame g) == identity && act (inverseFrame g) g == identity) = true := by
  decide +kernel

theorem proper_inverse (g : Frame) (hg : proper g = true) : proper (inverseFrame g) = true := by
  have h := List.all_eq_true.mp proper_inverse_table g (proper_mem_frames g hg)
  simp only [Bool.and_eq_true] at h
  exact h.1.1

theorem right_frame_inverse (g : Frame) (hg : proper g = true) : act g (inverseFrame g) = identity := by
  have h := List.all_eq_true.mp proper_inverse_table g (proper_mem_frames g hg)
  simp only [Bool.and_eq_true, beq_iff_eq] at h
  exact h.1.2

theorem left_frame_inverse (g : Frame) (hg : proper g = true) : act (inverseFrame g) g = identity := by
  have h := List.all_eq_true.mp proper_inverse_table g (proper_mem_frames g hg)
  simp only [Bool.and_eq_true, beq_iff_eq] at h
  exact h.2

theorem component_neg (x : Point) (i : Nat) : x.neg.component i = -(x.component i) := by
  match i with
  | 0 | 1 | 2 | 3 | 4 | _+5 => rfl
theorem signed_neg_point (x : Point) (i : Int) :
    signedComponent x.neg i = -(signedComponent x i) := by
  unfold signedComponent
  rw [component_neg]
  split <;> omega

theorem act_neg (g x : Point) : act g x.neg = (act g x).neg := by
  change Point.mk (signedComponent x.neg g.x) (signedComponent x.neg g.y)
    (signedComponent x.neg g.z) (signedComponent x.neg g.w) =
    Point.mk (-signedComponent x g.x) (-signedComponent x g.y)
      (-signedComponent x g.z) (-signedComponent x g.w)
  rw [signed_neg_point,signed_neg_point,signed_neg_point,signed_neg_point]

theorem add_neg_zero (x : Point) : x.add x.neg = zero := by
  cases x
  simp only [Point.add,Point.neg,zero,Point.mk.injEq]
  omega

theorem neg_add_zero (x : Point) : x.neg.add x = zero := by
  rw [add_comm_point,add_neg_zero]

theorem right_pose_inverse (p : Pose) (hp : proper p.g = true) :
    compose p (inverse p) = root := by
  simp only [compose,inverse,root]
  rw [right_frame_inverse p.g hp,act_neg,act_assoc p.g (inverseFrame p.g) p.t
    (goodFrame_of_proper p.g hp),right_frame_inverse p.g hp,act_identity,add_neg_zero]

theorem left_pose_inverse (p : Pose) (hp : proper p.g = true) :
    compose (inverse p) p = root := by
  simp only [compose,inverse,root]
  rw [left_frame_inverse p.g hp,neg_add_zero]

theorem inverse_proper (p : Pose) (hp : proper p.g = true) :
    proper (inverse p).g = true := proper_inverse p.g hp

theorem transform_inverse (p : Pose) (hp : proper p.g = true) (x : Point) :
    transform (inverse p) (transform p x) = x := by
  rw [← transform_compose (inverse p) p x (goodFrame_of_proper _ (inverse_proper p hp)),
    left_pose_inverse p hp]
  simp [transform,root,act_identity,Point.scale,zero,Point.add]

theorem transform_injective (p : Pose) (hp : proper p.g = true) :
    ∀ x y, transform p x = transform p y → x = y := by
  intro x y h
  have h2 := congrArg (transform (inverse p)) h
  simpa only [transform_inverse p hp] using h2

#print axioms proper_mem_frames
#print axioms frames_count
#print axioms right_pose_inverse
#print axioms left_pose_inverse
#print axioms transform_injective
end F129.Geometry
