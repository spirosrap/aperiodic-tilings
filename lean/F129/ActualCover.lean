import Normalization
set_option warningAsError true
namespace F129.Geometry

theorem compose_left_cancel (a b c : Pose) (ha : proper a.g = true)
    (h : compose a b = compose a c) : b = c := by
  have e := congrArg (compose (inverse a)) h
  rw [← pose_assoc (inverse a) a b (goodFrame_of_proper _ (inverse_proper a ha)),
      ← pose_assoc (inverse a) a c (goodFrame_of_proper _ (inverse_proper a ha)),
      left_pose_inverse a ha, pose_left_identity,pose_left_identity] at e
  exact e

theorem relative_covariance (x a b : Pose)
    (hx : proper x.g = true) (ha : proper a.g = true)
    (hxa : proper (compose x a).g = true) :
    relative (compose x a) (compose x b) = relative a b := by
  apply compose_left_cancel (compose x a) _ _ hxa
  rw [relative_reconstruct (compose x a) (compose x b) hxa,
    pose_assoc x a (relative a b) (goodFrame_of_proper x.g hx),relative_reconstruct a b ha]

theorem legal_covariance (P : List Pose) (x a b : Pose)
    (hx : proper x.g = true) (ha : proper a.g = true)
    (hxa : proper (compose x a).g = true) :
    legal P (compose x a) (compose x b) = legal P a b := by
  rw [legality_normalize P (compose x a) (compose x b) hxa,
    relative_covariance x a b hx ha hxa,← legality_normalize P a b ha]

theorem root_cells_eq_body : cells root = body := by decide
theorem root_exterior_eq_skin : exterior root = skin := by decide
theorem skin_odd : skin.all (fun c => decide (OddPoint c)) = true := by decide +kernel

theorem skin_outside (c : Point) (hc : c ∈ skin) : c ∉ body := by
  unfold skin at hc
  have hm := (List.mem_filter.mp (List.mem_eraseDups.mp hc)).2
  intro h
  have e := List.contains_iff_mem.mpr h
  rw [e] at hm
  contradiction

/-- Every exterior cell of the actual root has an actual normalized
    neighbour in the allowed 129-pose catalogue. This uses coverage of
    the whole odd lattice, not a finite-layout assumption. -/
theorem actual_normalized_cover {T : Tiling} (h : RegisteredLegal T)
    (x : Pose) (hx : T x) (c : Point) (hc : c ∈ skin) :
    ∃ r, r ∈ pstar ∧ T (compose x r) ∧ c ∈ cells r := by
  have hxproper := h.orientation x hx
  have hco : OddPoint c := of_decide_eq_true (List.all_eq_true.mp skin_odd c hc)
  let target : Cell := ⟨transform x c,transformed_odd x c (goodFrame_of_proper x.g hxproper) hco⟩
  obtain ⟨y,hy,hyc⟩ := h.covers target
  have hyneq : x ≠ y := by
    intro he
    have one : transform x c ∈ cells x := by simpa [← he] using hyc
    rw [root_cell_normalize x hxproper,root_cells_eq_body] at one
    obtain ⟨z,hz,heq⟩ := List.mem_map.mp one
    have eq := transform_injective x hxproper z c heq
    exact skin_outside c hc (eq ▸ hz)
  have houter : transform x c ∈ exterior x := by
    rw [root_exterior_normalize x hxproper,root_exterior_eq_skin]
    exact List.mem_map.mpr ⟨c,hc,rfl⟩
  have hlegal := h.pairwise x y hx hy
  have hrelative : relative x y ∈ pstar := by
    rcases (legal_iff pstar x y).mp hlegal with heq|⟨_,hn|hr⟩
    · exact False.elim (hyneq heq)
    · exact False.elim (hn ⟨transform x c,houter,hyc⟩)
    · exact hr
  refine ⟨relative x y,hrelative,?_ ,?_⟩
  · rw [relative_reconstruct x y hxproper]; exact hy
  · change transform x c ∈ cells y at hyc
    rw [cell_normalize x y hxproper] at hyc
    obtain ⟨z,hz,heq⟩ := List.mem_map.mp hyc
    exact (transform_injective x hxproper z c heq) ▸ hz

theorem actual_normalized_compatible {T : Tiling} (h : RegisteredLegal T)
    (x r s : Pose) (hx : T x) (hr : r ∈ pstar)
    (hxr : T (compose x r)) (hxs : T (compose x s)) :
    legal pstar r s = true := by
  rw [← legal_covariance pstar x r s (h.orientation x hx)
    (List.all_eq_true.mp contact_frames r hr) (h.orientation _ hxr)]
  exact h.pairwise _ _ hxr hxs

#print axioms legal_covariance
#print axioms actual_normalized_cover
#print axioms actual_normalized_compatible
end F129.Geometry
