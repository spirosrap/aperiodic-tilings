import RoleNormalization
import CNFBridge
set_option warningAsError true
namespace F129.Geometry
open F129.Resolution

noncomputable def actualAssign (T : Tiling) (x : Pose) (nb : Nat → Pose) (i : Nat) : Bool := by
  classical
  exact decide (T (compose x (nb i)))

theorem actualAssign_true (T : Tiling) (x : Pose) (nb : Nat → Pose) (i : Nat) :
    actualAssign T x nb i = true ↔ T (compose x (nb i)) := by
  classical
  simp [actualAssign]

theorem actualAssign_false (T : Tiling) (x : Pose) (nb : Nat → Pose) (i : Nat) :
    actualAssign T x nb i = false ↔ ¬ T (compose x (nb i)) := by
  classical
  simp [actualAssign]

/-- Geometric data must certify coverage and every conflict, and the bad-neighbour
    list for each child role must be exact. The SAT statements alone do not
    establish these hypotheses. -/
structure UData where
  nb : Nat → Pose
  slot : Nat → Pose
  hit : List (List Nat)
  clash : List (Nat × Nat)
  roles : List (Nat × List Nat)
  N : Nat
  cover : ∀ ids, ids ∈ hit → ∃ c, c ∈ skin ∧
    ∀ r, r ∈ pstar → c ∈ cells r → ∃ i, i ∈ ids ∧ 0 < i ∧ nb i = r
  conflict : ∀ q, q ∈ clash → 0 < q.1 ∧ 0 < q.2 ∧ nb q.1 ∈ pstar ∧
    legal pstar (nb q.1) (nb q.2) = false
  roleComplete : ∀ a, a ∈ children → ∃ r, r ∈ roles ∧ slot r.1 = a
  roleSound : ∀ r, r ∈ roles → slot r.1 ∈ children
  badSound : ∀ r, r ∈ roles → ∀ i, i ∈ r.2 → nb i ∈ pstar ∧
    ∃ b, b ∈ children ∧ legal pstar (relative (slot r.1) b) (nb i) = false
  badComplete : ∀ r, r ∈ roles → ∀ q, q ∈ pstar → ∀ b, b ∈ children →
    legal pstar (relative (slot r.1) b) q = false → ∃ i, i ∈ r.2 ∧ nb i = q
  bounds : ∀ c, c ∈ coverFormula hit clash → ∀ l, l ∈ c → l.natAbs ≤ N
  rolebounds : ∀ r, r ∈ roles → N < r.1 ∧ ∀ i, i ∈ r.2 → 0 < i ∧ i ≤ N
  uniqueFlags : ∀ r s, r ∈ roles → s ∈ roles → r.1 = s.1 → r = s

theorem UData.baseSat (D : UData) {T : Tiling} (h : RegisteredLegal T) (x : Pose) (hx : T x) :
    FormulaSat (actualAssign T x D.nb) (coverFormula D.hit D.clash) := by
  apply cover_formula_sat
  · intro ids hi
    obtain ⟨c,hc,hlist⟩ := D.cover ids hi
    obtain ⟨r,hr,hactual,hcell⟩ := actual_normalized_cover h x hx c hc
    obtain ⟨i,hi',hp,he⟩ := hlist r hr hcell
    refine ⟨i,hi',hp,(actualAssign_true T x D.nb i).mpr ?_⟩
    rwa [he]
  · intro pair hp
    obtain ⟨hi,hj,hr,hbad⟩ := D.conflict pair hp
    refine ⟨hi,hj,?_⟩
    intro hboth
    have e := actual_normalized_compatible h x (D.nb pair.1) (D.nb pair.2) hx hr
      ((actualAssign_true T x D.nb pair.1).mp hboth.1)
      ((actualAssign_true T x D.nb pair.2).mp hboth.2)
    rw [hbad] at e
    contradiction

theorem UData.role_iff (D : UData) (T : Tiling) (x : Pose) (r : Nat × List Nat) (hr : r ∈ D.roles) :
    RoleCompatible (actualAssign T x D.nb) r.2 ↔ GoodActualRole T x (D.slot r.1) := by
  constructor
  · intro hc q hq hactual b hb
    cases e : legal pstar (relative (D.slot r.1) b) q with
    | true => rfl
    | false =>
      obtain ⟨i,hi,he⟩ := D.badComplete r hr q hq b hb e
      have no := (actualAssign_false T x D.nb i).mp (hc i hi)
      apply False.elim (no (he.symm ▸ hactual))
  · intro good i hi
    apply (actualAssign_false T x D.nb i).mpr
    intro ha
    obtain ⟨hq,b,hb,hbad⟩ := D.badSound r hr i hi
    have e := good (D.nb i) hq ha b hb
    rw [hbad] at e
    contradiction

/-- Complete abstract U reduction, conditional only on exact geometry rows
    and the two unsatisfiability statements for their actual formulas. -/
theorem UData.U (D : UData)
    (missing : ∀ a, ¬ FormulaSat a (coverFormula D.hit D.clash ++
      (D.roles.map Prod.snd).map positiveClause))
    (multiple : ∀ a, ¬ FormulaSat a (coverFormula D.hit D.clash ++
      roleImplications D.roles ++ atLeastTwo D.roles))
    {T : Tiling} (h : RegisteredLegal T) (x : Pose) (hx : T x) :
    ∃ p, F129.Compatible (registeredRules T) x p ∧
      ∀ q, F129.Compatible (registeredRules T) x q → q = p := by
  have hbase := D.baseSat h x hx
  have allpos : ∀ r, r ∈ D.roles.map Prod.snd → ∀ i, i ∈ r → 0 < i := by
    intro r hr i hi
    obtain ⟨s,hs,rfl⟩ := List.mem_map.mp hr
    exact ((D.rolebounds s hs).2 i hi).1
  obtain ⟨bad,hbad,hc⟩ := U_exists_of_unsat _ _ _ allpos hbase missing
  obtain ⟨r,hr,he⟩ := List.mem_map.mp hbad
  have hrc : RoleCompatible (actualAssign T x D.nb) r.2 := he.symm ▸ hc
  let p := parentFor x (D.slot r.1) (h.orientation x hx) (D.roleSound r hr)
  have hp : F129.Compatible (registeredRules T) x p :=
    (compatible_role_iff h x _ hx (D.roleSound r hr)).mpr ((D.role_iff T x r hr).mp hrc)
  refine ⟨p,hp,?_⟩
  intro q hq
  obtain ⟨a,ha,heq⟩ := List.mem_map.mp hq.1
  change compose q.val a = x at heq
  obtain ⟨s,hs,hslot⟩ := D.roleComplete a ha
  have qeq : parentFor x (D.slot s.1) (h.orientation x hx) (D.roleSound s hs) = q := by
    apply Subtype.ext
    change parentFrom x (D.slot s.1) = q.val
    rw [hslot,← heq,parent_of_observed_child q a ha]
  have hscomp : F129.Compatible (registeredRules T) x (parentFor x (D.slot s.1) (h.orientation x hx) (D.roleSound s hs)) := qeq.symm ▸ hq
  have hsrole := (D.role_iff T x s hs).mpr ((compatible_role_iff h x _ hx (D.roleSound s hs)).mp hscomp)
  have eq := U_unique_of_unsat _ _ _ D.N D.bounds D.rolebounds D.uniqueFlags hbase multiple r s hr hs hrc hsrole
  subst s
  exact qeq.symm

#print axioms UData.baseSat
#print axioms UData.role_iff
#print axioms UData.U
end F129.Geometry
