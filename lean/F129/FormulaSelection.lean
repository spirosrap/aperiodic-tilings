import CNFBridge
set_option warningAsError true
set_option maxRecDepth 32768
namespace F129.Resolution
/-- Select increasing one-based clause IDs by a single traversal. Soundness
    as a subset does not rely on IDs being sorted, complete, or in range. -/
def selectClauses (f : List (List Int)) (ids : List Nat) (i : Nat := 1) : List (List Int) :=
  match f,ids with
  | [],_ => []
  | _,[] => []
  | c::cs,j::js => if i = j then c :: selectClauses cs js (i+1) else selectClauses cs (j::js) (i+1)

theorem selectClauses_subset (f : List (List Int)) (ids : List Nat) (i : Nat) :
    ∀ c, c ∈ selectClauses f ids i → c ∈ f := by
  induction f generalizing ids i with
  | nil => simp [selectClauses]
  | cons a fs ih =>
    cases ids with
    | nil => simp [selectClauses]
    | cons j js =>
      intro c hc
      by_cases e : i = j
      · simp only [selectClauses,e,ite_true,List.mem_cons] at hc
        rcases hc with h|h
        · exact List.mem_cons.mpr (Or.inl h)
        · exact List.mem_cons.mpr (Or.inr (ih js (j+1) c h))
      · simp only [selectClauses,e,ite_false] at hc
        exact List.mem_cons.mpr (Or.inr (ih (j::js) (i+1) c hc))

theorem selected_unsat (full sparse : List (List Int)) (ids : List Nat)
    (eq : sparse = selectClauses full ids) (h : ∀ a, ¬ FormulaSat a sparse) :
    ∀ a, ¬ FormulaSat a full := by
  intro a ha
  apply h a
  rw [eq]
  intro c hc
  exact ha c (selectClauses_subset full ids 1 c hc)

#print axioms selectClauses_subset
#print axioms selected_unsat
end F129.Resolution
