import Concrete
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry

theorem overlap_iff (a b : Pose) :
    overlap a b = true ↔ ∃ c, c ∈ cells a ∧ c ∈ cells b := by
  simp only [overlap, List.any_eq_true, List.contains_iff_mem]

theorem adjacent_iff (a b : Pose) :
    adjacent a b = true ↔ ∃ c, c ∈ exterior a ∧ c ∈ cells b := by
  simp only [adjacent, List.any_eq_true, List.contains_iff_mem]

theorem covers_iff_of_check (xs ys : List Point) (h : coversSame xs ys = true) :
    ∀ c, c ∈ xs ↔ c ∈ ys := by
  simp only [coversSame, Bool.and_eq_true, beq_iff_eq, List.all_eq_true,
    List.contains_iff_mem] at h
  intro c
  grind

/-- The concrete 240-cell supports really cover exactly the target cell set. -/
theorem concrete_coverage (c : Point) :
    c ∈ children.flatMap cells ↔ c ∈ doubledBody :=
  covers_iff_of_check _ _ child_dissection c

/-- Each concrete child cell occurs once in the concatenated list. -/
theorem concrete_no_duplicate_cells : (children.flatMap cells).Nodup := by decide +kernel

/-- Every listed contact is disjoint and touches the root. -/
theorem listed_contact (p : Pose) (hp : p ∈ pstar) :
    (¬ ∃ c, c ∈ cells root ∧ c ∈ cells p) ∧
      (∃ c, c ∈ exterior root ∧ c ∈ cells p) := by
  have h := List.all_eq_true.mp contact_geometry p hp
  simp only [touching, Bool.and_eq_true] at h
  constructor
  · intro hc
    have ht := (overlap_iff root p).mpr hc
    rw [ht] at h
    simp at h
  · exact (adjacent_iff root p).mp h.2

theorem sibling_rule (a b : Pose) (ha : a ∈ children) (hb : b ∈ children) :
    legal pstar a b = true :=
  List.all_eq_true.mp (List.all_eq_true.mp sibling_legality a ha) b hb

theorem legal_iff (P : List Pose) (a b : Pose) :
  legal P a b = true ↔
    a = b ∨ ((¬ ∃ c, c ∈ cells a ∧ c ∈ cells b) ∧
      ((¬ ∃ c, c ∈ exterior a ∧ c ∈ cells b) ∨ relative a b ∈ P)) := by
  simp only [legal, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq,
    List.contains_iff_mem]
  rw [← overlap_iff, ← adjacent_iff]
  cases overlap a b <;> cases adjacent a b <;> simp

#print axioms concrete_coverage
#print axioms concrete_no_duplicate_cells
#print axioms listed_contact
#print axioms sibling_rule
#print axioms legal_iff
end F129.Geometry
