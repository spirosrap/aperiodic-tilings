import GlobalBridge
import Reflection
set_option warningAsError true
namespace F129.Geometry

def OddPoint (c : Point) : Prop :=
  c.x % 2 = 1 ∧ c.y % 2 = 1 ∧ c.z % 2 = 1 ∧ c.w % 2 = 1

abbrev Cell := { c : Point // OddPoint c }
abbrev Tiling := Pose → Prop

structure RegisteredLegal (T : Tiling) : Prop where
  orientation : ∀ p, T p → proper p.g = true
  covers : ∀ c : Cell, ∃ p, T p ∧ c.val ∈ cells p
  pairwise : ∀ a b, T a → T b → legal pstar a b = true

def centre : Pose := ⟨identity,⟨1,1,1,1⟩⟩

def markedRules (T : Tiling) : F129.LocalRules Pose Pose Cell where
  present := T
  child := fun p x => x ∈ children.map (compose p)
  center := fun p => compose p centre
  owns := fun p c => c.val ∈ cells p
  exposed := fun p c => c.val ∈ exterior p
  observed := fun x y => T y ∧ (y = x ∨ adjacent x y = true)
  fits := fun a b => legal pstar a b = true

theorem legal_cell_owner_unique {T : Tiling} (h : RegisteredLegal T)
    {a b : Pose} {c : Cell} (ha : T a) (hb : T b)
    (hca : c.val ∈ cells a) (hcb : c.val ∈ cells b) : a = b := by
  rcases (legal_iff pstar a b).mp (h.pairwise a b ha hb) with heq | hbad
  · exact heq
  · exact False.elim (hbad.1 ⟨c.val,hca,hcb⟩)

/-- Six local hypotheses are now derived from the concrete registered tiling
    definitions; centre-socket transport, U, and Pr are explicit remaining
    inputs. This result does not assert that they are already verified. -/
theorem localHypotheses_of_three_obligations
    {T : Tiling} (h : RegisteredLegal T)
    (socket : ∀ p x, (markedRules T).child p x → x ≠ (markedRules T).center p →
      ∃ c, (markedRules T).exposed x c ∧ (markedRules T).owns ((markedRules T).center p) c)
    (unique : ∀ x, T x → ∃ p, F129.Compatible (markedRules T) x p ∧
      ∀ q, F129.Compatible (markedRules T) x q → q = p)
    (presence : ∀ x p, T x → F129.Compatible (markedRules T) x p →
      T ((markedRules T).center p) → ∀ y, (markedRules T).child p y →
        y = x ∨ y = (markedRules T).center p ∨
        (markedRules T).observed x y ∨ (markedRules T).observed ((markedRules T).center p) y) :
    F129.LocalHypotheses (markedRules T) := by
  constructor
  · exact h.covers
  · intro x y hx hy
    exact hy.1
  · intro x y c hx hy he ho
    exact ⟨hy, Or.inr ((adjacent_iff x y).mpr ⟨c.val,he,ho⟩)⟩
  · exact h.pairwise
  · intro a b c hfit ha hb
    rcases (legal_iff pstar a b).mp hfit with heq | hbad
    · exact heq
    · exact False.elim (hbad.1 ⟨c.val,ha,hb⟩)
  · intro p
    change compose p centre ∈ children.map (compose p)
    exact List.mem_map.mpr ⟨centre, by simp [children, centre, identity], rfl⟩
  · exact socket
  · exact unique
  · exact presence

theorem unique_parent_for_registered_tiling
    {T : Tiling} (h : F129.LocalHypotheses (markedRules T))
    (x : Pose) (hx : T x) :
    ∃ p, F129.Complete (markedRules T) p ∧ (markedRules T).child p x ∧
      ∀ q, F129.Complete (markedRules T) q → (markedRules T).child q x → q = p :=
  F129.unique_complete_parent h x hx

#print axioms legal_cell_owner_unique
#print axioms localHypotheses_of_three_obligations
#print axioms unique_parent_for_registered_tiling
end F129.Geometry
