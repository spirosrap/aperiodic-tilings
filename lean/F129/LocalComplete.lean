import UConcrete
import PrConcrete
set_option warningAsError true
namespace F129.Geometry

theorem F129_local {T : Tiling} (h : RegisteredLegal T) :
    F129.LocalHypotheses (registeredRules T) :=
  registered_hypotheses_of_U_Pr h (F129_U h) (F129_Pr h)

theorem F129_unique_complete_parent {T : Tiling} (h : RegisteredLegal T) (x : Pose) (hx : T x) :
    ∃ p, F129.Complete (registeredRules T) p ∧ (registeredRules T).child p x ∧
      ∀ q, F129.Complete (registeredRules T) q → (registeredRules T).child q x → q = p :=
  F129.unique_complete_parent (F129_local h) x hx

#print axioms F129_local
#print axioms F129_unique_complete_parent
end F129.Geometry
