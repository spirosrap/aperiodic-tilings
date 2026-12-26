import Std
set_option warningAsError true
namespace F129.Resolution

/-- One-based, signed DIMACS literals. The resolution pivot must be nonzero. -/
def LitTrue (a : Nat → Bool) (l : Int) : Prop :=
  a l.natAbs = decide (0 < l)
def ClauseSat (a : Nat → Bool) (c : List Int) : Prop :=
  ∃ l, l ∈ c ∧ LitTrue a l
def FormulaSat (a : Nat → Bool) (f : List (List Int)) : Prop :=
  ∀ c, c ∈ f → ClauseSat a c
def resolve (c d : List Int) (l : Int) : List Int :=
  ((c.filter (· != l)) ++ (d.filter (· != -l))).eraseDups

theorem complementary (a : Nat → Bool) (l : Int) (hl : l ≠ 0) :
    ¬ (LitTrue a l ∧ LitTrue a (-l)) := by
  intro h
  unfold LitTrue at h
  rw [Int.natAbs_neg] at h
  by_cases hp : 0 < l
  · have hn : ¬ l < 0 := by omega
    simp [hp, hn] at h
  · have hn : l < 0 := by omega
    simp [hp, hn] at h

/-- A resolution step is sound even if the two inputs contain additional
    literals or duplicate occurrences. No SAT solver is trusted. -/
theorem resolution_sound {a : Nat → Bool} {c d : List Int} (l : Int) (hl : l ≠ 0)
    (hc : ClauseSat a c) (hd : ClauseSat a d) :
    ClauseSat a (resolve c d l) := by
  obtain ⟨x,hx,htx⟩ := hc
  obtain ⟨y,hy,hty⟩ := hd
  by_cases he : x = l
  · have hne : y ≠ -l := by
      intro h
      exact complementary a l hl ⟨he ▸ htx,h ▸ hty⟩
    refine ⟨y,?_ ,hty⟩
    simp only [resolve,List.mem_eraseDups,List.mem_append,List.mem_filter]
    exact Or.inr ⟨hy,by simpa using hne⟩
  · refine ⟨x,?_ ,htx⟩
    simp only [resolve,List.mem_eraseDups,List.mem_append,List.mem_filter]
    exact Or.inl ⟨hx,by simpa using he⟩

theorem weaken {a : Nat → Bool} {c d : List Int}
    (hsub : c.all d.contains = true) (hc : ClauseSat a c) :
    ClauseSat a d := by
  obtain ⟨x,hx,ht⟩ := hc
  exact ⟨x,List.contains_iff_mem.mp (List.all_eq_true.mp hsub x hx),ht⟩

theorem base_at {a : Nat → Bool} {f : List (List Int)} (h : FormulaSat a f)
    (i : Nat) (hi : i < f.length) : ClauseSat a f[i] :=
  h _ (List.getElem_mem hi)

theorem base_block {a : Nat → Bool} {blocks : List (List (List Int))}
    (h : FormulaSat a blocks.flatten) (i : Nat) (hi : i < blocks.length)
    (j : Nat) (hj : j < (blocks[i]).length) : ClauseSat a (blocks[i])[j] :=
  h _ (List.mem_flatten.mpr ⟨blocks[i],List.getElem_mem hi,List.getElem_mem hj⟩)

theorem empty_false {a : Nat → Bool} (h : ClauseSat a []) : False := by
  obtain ⟨x,hx,_⟩ := h
  simp at hx

#print axioms resolution_sound
#print axioms weaken
end F129.Resolution
