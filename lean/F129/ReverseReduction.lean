import Std
set_option warningAsError true
namespace F129.Reverse
universe u
variable {A : Type u}

/-- An abstract finite universe of parent poses implied by a single allowed
    contact between marked children. The algebraic laws are hypotheses, to
    be instantiated with exact signed affine geometry. -/
def candidates (mul : A → A → A) (inv : A → A)
    (children allowed : List A) : List A :=
  children.flatMap fun a =>
    children.flatMap fun b =>
      allowed.map fun r => mul (mul a r) (inv b)

theorem reconstruct_parent (mul : A → A → A) (inv : A → A) (e : A)
    (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (left_id : ∀ a, mul e a = a)
    (right_id : ∀ a, mul a e = a)
    (right_inv : ∀ a, mul a (inv a) = e)
    (a b q r : A)
    (hr : r = mul (inv a) (mul q b)) :
    q = mul (mul a r) (inv b) := by
  have h : mul a r = mul q b := by
    rw [hr, ← assoc, right_inv, left_id]
  rw [h, assoc, right_inv, right_id]

theorem admitted_parent_in_candidates (mul : A → A → A) (inv : A → A) (e : A)
    (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (left_id : ∀ a, mul e a = a)
    (right_id : ∀ a, mul a e = a)
    (right_inv : ∀ a, mul a (inv a) = e)
    (children allowed : List A) (q : A)
    (wh : ∃ a, a ∈ children ∧ ∃ b, b ∈ children ∧
      ∃ r, r ∈ allowed ∧ r = mul (inv a) (mul q b)) :
    q ∈ candidates mul inv children allowed := by
  obtain ⟨a, ha, b, hb, r, hr, he⟩ := wh
  have eq := reconstruct_parent mul inv e assoc left_id right_id right_inv a b q r he
  exact List.mem_flatMap.mpr ⟨a,ha,List.mem_flatMap.mpr ⟨b,hb,
    List.mem_map.mpr ⟨r,hr,eq.symm⟩⟩⟩

/-- If every finite candidate has an accepted/rejected certificate, the
    coverage lemma extends that classification to all poses admitting a
    touching child contact. The checker must establish the premise. -/
theorem lift_finite_check (mul : A → A → A) (inv : A → A) (e : A)
    (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (left_id : ∀ a, mul e a = a)
    (right_id : ∀ a, mul a e = a)
    (right_inv : ∀ a, mul a (inv a) = e)
    (children allowed : List A)
    (Good : A → Prop) (Admitted : A → Prop)
    (seed : ∀ q, Admitted q → ∃ a, a ∈ children ∧ ∃ b, b ∈ children ∧
      ∃ r, r ∈ allowed ∧ r = mul (inv a) (mul q b))
    (finite_check : ∀ q, q ∈ candidates mul inv children allowed →
      Admitted q → Good q) :
    ∀ q, Admitted q → Good q := by
  intro q h
  exact finite_check q
    (admitted_parent_in_candidates mul inv e assoc left_id right_id right_inv
      children allowed q (seed q h)) h

#print axioms reconstruct_parent
#print axioms admitted_parent_in_candidates
#print axioms lift_finite_check
end F129.Reverse
