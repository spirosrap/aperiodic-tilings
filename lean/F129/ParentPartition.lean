import LocalComplete
import FullC1
import FrameClosure
set_option warningAsError true
set_option maxRecDepth 16384
set_option maxHeartbeats 0
namespace F129.Geometry

def CompleteParent (T : Tiling) (p : RegisteredParent) : Prop := F129.Complete (registeredRules T) p

theorem completePar_covers {T : Tiling} (h : RegisteredLegal T) (c : Cell) :
    ∃ p : RegisteredParent, CompleteParent T p ∧ c.val ∈ parentCells p.val := by
  obtain ⟨x,hx,hc⟩ := h.covers c
  obtain ⟨p,hp,hchild,_⟩ := F129_unique_complete_parent h x hx
  obtain ⟨a,ha,he⟩ := List.mem_map.mp hchild
  exact ⟨p,hp,(parent_cover p.val (goodFrame_of_proper _ p.property) _).mpr ⟨a,ha,he.symm ▸ hc⟩⟩

theorem completePar_disjoint {T : Tiling} (h : RegisteredLegal T)
    (p q : RegisteredParent) (hp : CompleteParent T p) (hq : CompleteParent T q)
    (x : Point) (hx : x ∈ parentCells p.val) (hy : x ∈ parentCells q.val) : p = q := by
  have hpp := goodFrame_of_proper _ p.property
  have hqp := goodFrame_of_proper _ q.property
  obtain ⟨a,ha,hxa⟩ := (parent_cover p.val hpp x).mp hx
  obtain ⟨b,hb,hxb⟩ := (parent_cover q.val hqp x).mp hy
  have hpa : (registeredRules T).child p (compose p.val a) := List.mem_map.mpr ⟨a,ha,rfl⟩
  have hqb : (registeredRules T).child q (compose q.val b) := List.mem_map.mpr ⟨b,hb,rfl⟩
  have hodd := every_cell_odd (compose p.val a) (goodFrame_of_proper _ (compose_child_proper p.val a p.property ha)) x hxa
  let c : Cell := ⟨x,hodd⟩
  have he := legal_cell_owner_unique h (c:=c) (hp _ hpa) (hq _ hqb) hxa hxb
  exact F129.complete_parents_disjoint_or_equal (F129_local h) hp hq hpa (he.symm ▸ hqb)

theorem relative_proper (p q : Pose) (hp : proper p.g = true) (hq : proper q.g = true) :
    proper (relative p q).g = true := compose_proper (inverse p) q (inverse_proper p hp) hq

theorem dirs_invariant_table : properFrames.all (fun g => dirs.all (fun d => dirs.contains (act g d))) = true := by decide +kernel

theorem dirs_invariant (g : Frame) (hg : proper g = true) (d : Point) (hd : d ∈ dirs) : act g d ∈ dirs :=
  List.contains_iff_mem.mp (List.all_eq_true.mp (List.all_eq_true.mp dirs_invariant_table g (proper_mem_frames _ hg)) d hd)

theorem transform_add_dir (p : Pose) (x d : Point) :
    transform p (x.add d) = (transform p x).add (act p.g d) := by
  unfold transform
  rw [act_add]
  rw [add_assoc_point,add_comm_point (act p.g d) (p.t.scale 2),← add_assoc_point]

theorem parent_normalize (p q : Pose) (hp : proper p.g = true) :
    parentCells q = (parentCells (relative p q)).map (transform p) := by
  unfold parentCells
  rw [List.map_map]
  have he : (transform p) ∘ (transform (relative p q)) = transform q := by
    funext x
    change transform p (transform (relative p q) x) = transform q x
    rw [← transform_compose p (relative p q) x (goodFrame_of_proper _ hp),relative_reconstruct p q hp]
  rw [he]

theorem parent_root_normalize (p : Pose) :
    parentCells p = doubledBody.map (transform p) := rfl

theorem admitted_of_complete_touch {T : Tiling} (h : RegisteredLegal T)
    (p q : RegisteredParent) (hp : CompleteParent T p) (hq : CompleteParent T q) (hn : p ≠ q)
    (x d : Point) (hx : x ∈ parentCells p.val) (hd : d ∈ dirs) (hy : x.add d ∈ parentCells q.val) :
    ParentAdmitted (relative p.val q.val) := by
  have hrel := relative_proper p.val q.val p.property q.property
  refine ⟨hrel,⟨?_,?_⟩,?_⟩
  · rintro ⟨z,hz,hzr⟩
    apply hn (completePar_disjoint h p q hp hq (transform p.val z) ?_ ?_)
    · exact List.mem_map.mpr ⟨z,hz,rfl⟩
    · rw [parent_normalize p.val q.val p.property]
      exact List.mem_map.mpr ⟨z,hzr,rfl⟩
  · obtain ⟨z,hz,hzx⟩ := List.mem_map.mp hx
    let d' := act (inverse p.val).g d
    have hd' := dirs_invariant _ (inverse_proper p.val p.property) _ hd
    have he : act p.val.g d' = d := by
      change act p.val.g (act (inverse p.val).g d) = d
      rw [act_assoc _ _ _ (goodFrame_of_proper _ p.property)]
      change act (act p.val.g (inverseFrame p.val.g)) d = d
      rw [right_frame_inverse _ p.property,act_identity]
    refine ⟨z,hz,d',hd',?_⟩
    rw [parent_normalize p.val q.val p.property] at hy
    obtain ⟨u,hu,heu⟩ := List.mem_map.mp hy
    have heq : transform p.val (z.add d') = transform p.val u := by
      rw [transform_add_dir,he,hzx,heu]
    exact (transform_injective p.val p.property _ _ heq).symm ▸ hu
  · intro a ha b hb
    have hpa : T (compose p.val a) := hp _ (List.mem_map.mpr ⟨a,ha,rfl⟩)
    have hqb : T (compose q.val b) := hq _ (List.mem_map.mpr ⟨b,hb,rfl⟩)
    have hg := h.pairwise _ _ hpa hqb
    have he : compose p.val (compose (relative p.val q.val) b) = compose q.val b := by
      rw [← pose_assoc p.val _ _ (goodFrame_of_proper _ p.property),relative_reconstruct _ _ p.property]
    rw [← legal_covariance pstar p.val a (compose (relative p.val q.val) b) p.property
      (List.all_eq_true.mp proper_children a ha) (compose_child_proper _ a p.property ha),he]
    exact hg

#print axioms completePar_covers
#print axioms completePar_disjoint
#print axioms relative_proper
#print axioms admitted_of_complete_touch
end F129.Geometry
