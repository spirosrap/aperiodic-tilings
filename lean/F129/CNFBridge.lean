import ResolutionBase
set_option warningAsError true
namespace F129.Resolution

def positiveClause (ids : List Nat) : List Int := ids.map Int.ofNat
def negLit (i : Nat) : Int := -(Int.ofNat i)

def coverFormula (hit : List (List Nat)) (clash : List (Nat × Nat)) : List (List Int) :=
  hit.map positiveClause ++ clash.map (fun (i,j) => [negLit i,negLit j])

theorem positive_lit {a : Nat → Bool} {i : Nat} (hi : 0 < i) (h : a i = true) :
    LitTrue a (Int.ofNat i) := by
  simp [LitTrue, hi, h]

theorem negative_lit {a : Nat → Bool} {i : Nat} (_hi : 0 < i) (h : a i = false) :
    LitTrue a (negLit i) := by
  simp [LitTrue, negLit, h]

theorem append_formula (a : Nat → Bool) (c d : List (List Int)) :
    FormulaSat a (c ++ d) ↔ FormulaSat a c ∧ FormulaSat a d := by
  constructor
  · intro h
    exact ⟨fun x hx => h x (List.mem_append.mpr (Or.inl hx)),
           fun x hx => h x (List.mem_append.mpr (Or.inr hx))⟩
  · rintro ⟨hc,hd⟩ x hx
    rcases List.mem_append.mp hx with h|h
    · exact hc x h
    · exact hd x h

theorem positive_clause_sat (a : Nat → Bool) (ids : List Nat)
    (h : ∃ i, i ∈ ids ∧ 0 < i ∧ a i = true) :
    ClauseSat a (positiveClause ids) := by
  obtain ⟨i,hi,hp,ht⟩ := h
  exact ⟨Int.ofNat i,List.mem_map.mpr ⟨i,hi,rfl⟩,positive_lit hp ht⟩

theorem negative_pair_sat (a : Nat → Bool) (i j : Nat) (hi : 0 < i) (hj : 0 < j)
    (h : ¬ (a i = true ∧ a j = true)) :
    ClauseSat a [negLit i,negLit j] := by
  cases he : a i with
  | false => exact ⟨negLit i,by simp,negative_lit hi he⟩
  | true =>
    cases hj' : a j with
    | false => exact ⟨negLit j,by simp,negative_lit hj hj'⟩
    | true => exact False.elim (h ⟨he,hj'⟩)

theorem cover_formula_sat (a : Nat → Bool) (hit : List (List Nat)) (clash : List (Nat×Nat))
    (coverage : ∀ c, c ∈ hit → ∃ i, i ∈ c ∧ 0 < i ∧ a i = true)
    (compatible : ∀ pair, pair ∈ clash →
      0 < pair.1 ∧ 0 < pair.2 ∧ ¬ (a pair.1 = true ∧ a pair.2 = true)) :
    FormulaSat a (coverFormula hit clash) := by
  apply (append_formula a _ _).mpr
  constructor
  · intro cl hcl
    obtain ⟨ids,hi,rfl⟩ := List.mem_map.mp hcl
    exact positive_clause_sat a ids (coverage ids hi)
  · intro cl hcl
    obtain ⟨pair,hp,rfl⟩ := List.mem_map.mp hcl
    have h := compatible pair hp
    exact negative_pair_sat a pair.1 pair.2 h.1 h.2.1 h.2.2

def RoleCompatible (a : Nat → Bool) (bad : List Nat) : Prop :=
  ∀ i, i ∈ bad → a i = false

/-- The no-compatible-parent SAT formula adds one positive clause per
    role containing its incompatible-neighbour identifiers. Its
    unsatisfiability, together with a legal cover assignment, implies
    a compatible role exists. No enumeration completeness assumed. -/
theorem U_exists_of_unsat (a : Nat → Bool) (base : List (List Int)) (bad : List (List Nat))
    (allpos : ∀ r, r ∈ bad → ∀ i, i ∈ r → 0 < i)
    (hbase : FormulaSat a base)
    (unsat : ∀ a', ¬ FormulaSat a' (base ++ bad.map positiveClause)) :
    ∃ r, r ∈ bad ∧ RoleCompatible a r := by
  classical
  by_cases h : ∃ r, r ∈ bad ∧ RoleCompatible a r
  · exact h
  · exfalso
    apply unsat a
    apply (append_formula a _ _).mpr
    refine ⟨hbase,?_⟩
    intro cl hcl
    obtain ⟨ids,hi,rfl⟩ := List.mem_map.mp hcl
    apply positive_clause_sat
    by_cases hx : ∃ i, i ∈ ids ∧ a i = true
    · obtain ⟨i,hm,ht⟩ := hx
      exact ⟨i,hm,allpos ids hi i hm,ht⟩
    · exfalso
      apply h
      refine ⟨ids,hi,?_⟩
      intro i hm
      cases e : a i with
      | false => rfl
      | true => exact False.elim (hx ⟨i,hm,e⟩)

def roleImplications (roles : List (Nat × List Nat)) : List (List Int) :=
  roles.flatMap fun r => r.2.map fun i => [negLit r.1,negLit i]

def atLeastTwo (roles : List (Nat × List Nat)) : List (List Int) :=
  roles.map fun r => positiveClause ((roles.map Prod.fst).filter (· != r.1))

theorem formula_congr (a b : Nat → Bool) (f : List (List Int))
    (h : FormulaSat a f)
    (agree : ∀ c, c ∈ f → ∀ l, l ∈ c → a l.natAbs = b l.natAbs) :
    FormulaSat b f := by
  intro c hc
  obtain ⟨l,hl,ht⟩ := h c hc
  refine ⟨l,hl,?_⟩
  unfold LitTrue at ht ⊢
  rw [← agree c hc l hl]
  exact ht

/-- Unsatisfiability of the two-role formula precludes any two different
    compatible roles. Role IDs are disjoint from neighbour IDs. -/
theorem U_unique_of_unsat (a : Nat → Bool) (base : List (List Int))
    (roles : List (Nat × List Nat)) (N : Nat)
    (bounds : ∀ c, c ∈ base → ∀ l, l ∈ c → l.natAbs ≤ N)
    (rolebounds : ∀ r, r ∈ roles → N < r.1 ∧ ∀ i, i ∈ r.2 → 0 < i ∧ i ≤ N)
    (uniqueFlags : ∀ r s, r ∈ roles → s ∈ roles → r.1 = s.1 → r = s)
    (hbase : FormulaSat a base)
    (unsat : ∀ b, ¬ FormulaSat b (base ++ roleImplications roles ++ atLeastTwo roles))
    (r s : Nat × List Nat) (hr : r ∈ roles) (hs : s ∈ roles)
    (hcr : RoleCompatible a r.2) (hcs : RoleCompatible a s.2) :
    r = s := by
  by_cases he : r.1 = s.1
  · exact uniqueFlags r s hr hs he
  · exfalso
    let b : Nat → Bool := fun i => if i ≤ N then a i else decide (i = r.1 ∨ i = s.1)
    have same : ∀ i, i ≤ N → b i = a i := by
      intro i hi
      simp [b,hi]
    have hrb := (rolebounds r hr).1
    have hsb := (rolebounds s hs).1
    have br : b r.1 = true := by simp [b,show ¬ r.1 ≤ N by omega]
    have bs : b s.1 = true := by simp [b,show ¬ s.1 ≤ N by omega]
    have baseSat : FormulaSat b base :=
      formula_congr a b base hbase (fun c hc l hl => (same _ (bounds c hc l hl)).symm)
    have implications : FormulaSat b (roleImplications roles) := by
      intro cl hcl
      obtain ⟨t,ht,hrest⟩ := List.mem_flatMap.mp hcl
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hrest
      have htbound := rolebounds t ht
      have hibound := htbound.2 i hi
      apply negative_pair_sat b t.1 i (by omega) hibound.1
      intro hab
      have flag : t.1 = r.1 ∨ t.1 = s.1 := by
        simpa [b,show ¬ t.1 ≤ N by omega] using hab.1
      have hib : a i = true := by simpa [same i hibound.2] using hab.2
      rcases flag with eq|eq
      · have et := uniqueFlags t r ht hr eq
        have c := hcr i (et ▸ hi)
        rw [hib] at c
        contradiction
      · have et := uniqueFlags t s ht hs eq
        have c := hcs i (et ▸ hi)
        rw [hib] at c
        contradiction
    have two : FormulaSat b (atLeastTwo roles) := by
      intro cl hcl
      obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hcl
      apply positive_clause_sat
      by_cases eq : r.1 = t.1
      · have hne : s.1 ≠ t.1 := by omega
        refine ⟨s.1,?_ ,by omega,bs⟩
        exact List.mem_filter.mpr ⟨List.mem_map.mpr ⟨s,hs,rfl⟩,by simpa using hne⟩
      · refine ⟨r.1,?_ ,by omega,br⟩
        exact List.mem_filter.mpr ⟨List.mem_map.mpr ⟨r,hr,rfl⟩,by simpa using eq⟩
    exact unsat b ((append_formula b _ _).mpr ⟨(append_formula b _ _).mpr ⟨baseSat,implications⟩,two⟩)

def missingImplications (fs : List (Nat × List Nat)) : List (List Int) :=
  fs.flatMap fun f => f.2.map fun i => [negLit f.1,negLit i]

def someFlag (fs : List (Nat × List Nat)) : List (List Int) :=
  [positiveClause (fs.map Prod.fst)]

/-- A flag for a hypothesized missing child is compatible with the CNF
    only when all actual first/second-neighbour indicators that supply
    that child are false. Unsat proves every required child is supplied. -/
theorem Pr_present_of_unsat (a : Nat → Bool) (base : List (List Int))
    (fs : List (Nat × List Nat)) (N : Nat)
    (bounds : ∀ c, c ∈ base → ∀ l, l ∈ c → l.natAbs ≤ N)
    (flagbounds : ∀ f, f ∈ fs → N < f.1 ∧ ∀ i, i ∈ f.2 → 0 < i ∧ i ≤ N)
    (uniqueFlags : ∀ r s, r ∈ fs → s ∈ fs → r.1 = s.1 → r = s)
    (hbase : FormulaSat a base)
    (unsat : ∀ b, ¬ FormulaSat b (base ++ missingImplications fs ++ someFlag fs))
    (f : Nat × List Nat) (hf : f ∈ fs) :
    ∃ i, i ∈ f.2 ∧ a i = true := by
  classical
  by_cases hex : ∃ i, i ∈ f.2 ∧ a i = true
  · exact hex
  · exfalso
    let b : Nat → Bool := fun i => if i ≤ N then a i else decide (i = f.1)
    have same : ∀ i, i ≤ N → b i = a i := by
      intro i hi
      simp [b,hi]
    have hfb := (flagbounds f hf).1
    have fb : b f.1 = true := by simp [b,show ¬ f.1 ≤ N by omega]
    have baseSat : FormulaSat b base :=
      formula_congr a b base hbase (fun c hc l hl => (same _ (bounds c hc l hl)).symm)
    have implications : FormulaSat b (missingImplications fs) := by
      intro cl hcl
      obtain ⟨t,ht,hrest⟩ := List.mem_flatMap.mp hcl
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hrest
      have htbound := flagbounds t ht
      have hibound := htbound.2 i hi
      apply negative_pair_sat b t.1 i (by omega) hibound.1
      intro hab
      have flag : t.1 = f.1 := by
        simpa [b,show ¬ t.1 ≤ N by omega] using hab.1
      have hib : a i = true := by simpa [same i hibound.2] using hab.2
      have et := uniqueFlags t f ht hf flag
      exact hex ⟨i,et ▸ hi,hib⟩
    have some : FormulaSat b (someFlag fs) := by
      intro cl hcl
      have eq : cl = positiveClause (fs.map Prod.fst) := by simpa [someFlag] using hcl
      rw [eq]
      exact positive_clause_sat b _ ⟨f.1,List.mem_map.mpr ⟨f,hf,rfl⟩,by omega,fb⟩
    exact unsat b ((append_formula b _ _).mpr ⟨(append_formula b _ _).mpr ⟨baseSat,implications⟩,some⟩)

#print axioms cover_formula_sat
#print axioms U_exists_of_unsat
#print axioms U_unique_of_unsat
#print axioms Pr_present_of_unsat
end F129.Resolution
