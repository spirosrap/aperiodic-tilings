import Roles
set_option warningAsError true
namespace F129.Geometry

theorem relative_compose (x r : Pose) (hx : proper x.g = true) :
    relative x (compose x r) = r := by
  rw [relative,← pose_assoc (inverse x) x r (goodFrame_of_proper _ (inverse_proper x hx)),
    left_pose_inverse x hx,pose_left_identity]

theorem relative_child_proper (a b : Pose) (ha : a ∈ children) (hb : b ∈ children) :
    proper (relative a b).g = true :=
  compose_child_proper (inverse a) b
    (inverse_proper a (List.all_eq_true.mp proper_children a ha)) hb

theorem family_root_legal (a b : Pose) (ha : a ∈ children) (hb : b ∈ children) :
    legal pstar (relative a b) root = true := by
  have hap := List.all_eq_true.mp proper_children a ha
  have hbp := List.all_eq_true.mp proper_children b hb
  have hrel := relative_child_proper a b ha hb
  have he := relative_reconstruct a b hap
  have hproper : proper (compose a (relative a b)).g = true := by rwa [he]
  rw [← legal_covariance pstar a (relative a b) root hap hrel hproper,
      he,pose_right_identity a (goodFrame_of_proper a.g hap)]
  exact sibling_rule b a hb ha

def GoodActualRole (T : Tiling) (x a : Pose) : Prop :=
  ∀ r, r ∈ pstar → T (compose x r) → ∀ b, b ∈ children →
    legal pstar (relative a b) r = true

theorem observed_listed (T : Tiling) (x r : Pose)
    (hx : proper x.g = true) (hr : r ∈ pstar) (hxr : T (compose x r)) :
    (registeredRules T).observed x (compose x r) := by
  refine ⟨hxr,Or.inr ?_⟩
  rw [adjacency_normalize x (compose x r) hx,relative_compose x r hx]
  exact (adjacent_iff root r).mpr (listed_contact r hr).2

theorem observed_nonself_relative {T : Tiling} (h : RegisteredLegal T) (x y : Pose)
    (hx : T x) (hy : (registeredRules T).observed x y) (hne : x ≠ y) :
    relative x y ∈ pstar := by
  have hl := h.pairwise x y hx hy.1
  rcases (legal_iff pstar x y).mp hl with he|⟨_,hn|hr⟩
  · exact False.elim (hne he)
  · rcases hy.2 with hs|ha
    · exact False.elim (hne hs.symm)
    · exact False.elim (hn ((adjacent_iff x y).mp ha))
  · exact hr

theorem compatible_role_iff {T : Tiling} (h : RegisteredLegal T)
    (x a : Pose) (hx : T x) (ha : a ∈ children) :
    F129.Compatible (registeredRules T) x (parentFor x a (h.orientation x hx) ha) ↔
      GoodActualRole T x a := by
  let p := parentFor x a (h.orientation x hx) ha
  have hxp := h.orientation x hx
  constructor
  · intro hc r hr hxr b hb
    have hz : compose p.val b ∈ children.map (compose p.val) :=
      List.mem_map.mpr ⟨b,hb,rfl⟩
    have ho := observed_listed T x r hxp hr hxr
    have hl := hc.2 (compose p.val b) hz (compose x r) ho
    change legal pstar (compose (parentFrom x a) b) (compose x r) = true at hl
    rw [role_child x a b hxp] at hl
    have hproper : proper (compose x (relative a b)).g = true := by
      rw [← role_child x a b hxp]
      exact compose_child_proper _ b (parentFrom_proper x a hxp ha) hb
    rw [legal_covariance pstar x (relative a b) r hxp (relative_child_proper a b ha hb) hproper] at hl
    exact hl
  · intro good
    refine ⟨?_,?_⟩
    · change x ∈ children.map (compose p.val)
      exact List.mem_map.mpr ⟨a,ha,role_root x a hxp ha⟩
    · intro z hz y hy
      obtain ⟨b,hb,hbz⟩ := List.mem_map.mp hz
      change compose (parentFrom x a) b = z at hbz
      rw [role_child x a b hxp] at hbz
      have hproper : proper (compose x (relative a b)).g = true := by
        rw [← role_child x a b hxp]
        exact compose_child_proper _ b (parentFrom_proper x a hxp ha) hb
      change legal pstar z y = true
      rw [← hbz]
      by_cases he : x = y
      · calc
          legal pstar (compose x (relative a b)) y = legal pstar (compose x (relative a b)) (compose x root) := by rw [← he, pose_right_identity x (goodFrame_of_proper x.g hxp)]
          _ = legal pstar (relative a b) root := legal_covariance pstar x (relative a b) root hxp (relative_child_proper a b ha hb) hproper
          _ = true := family_root_legal a b ha hb
      · have hr := observed_nonself_relative h x y hx hy he
        have heq := relative_reconstruct x y hxp
        have hy' : T (compose x (relative x y)) := heq.symm ▸ hy.1
        calc
          legal pstar (compose x (relative a b)) y =
              legal pstar (compose x (relative a b)) (compose x (relative x y)) := congrArg _ heq.symm
          _ = legal pstar (relative a b) (relative x y) :=
            legal_covariance pstar x (relative a b) (relative x y) hxp
              (relative_child_proper a b ha hb) hproper
          _ = true := good _ hr hy' b hb

#print axioms relative_compose
#print axioms relative_child_proper
#print axioms family_root_legal
#print axioms compatible_role_iff
end F129.Geometry
