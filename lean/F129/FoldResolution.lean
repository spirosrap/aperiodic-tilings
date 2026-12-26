import ResolutionBase
set_option warningAsError true
namespace F129.Resolution

abbrev CertifiedStep (a : Nat → Bool) :=
  { s : Int × List Int // s.1 ≠ 0 ∧ ClauseSat a s.2 }

def foldResolve (c : List Int) (steps : List (Int × List Int)) : List Int :=
  steps.foldl (fun r s => resolve r s.2 s.1) c

theorem certified_fold_sound {a : Nat → Bool} (c : List Int)
    (h : ClauseSat a c) (steps : List (CertifiedStep a)) :
    ClauseSat a (foldResolve c (steps.map Subtype.val)) := by
  induction steps generalizing c with
  | nil => exact h
  | cons s ss ih =>
    exact ih (resolve c s.val.2 s.val.1)
      (resolution_sound s.val.1 s.property.1 h s.property.2)

#print axioms certified_fold_sound
end F129.Resolution
