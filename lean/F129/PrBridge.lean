import UGeometryRows
set_option warningAsError true
set_option maxRecDepth 8192
namespace F129.Geometry
open F129.Resolution

def nmax (second : Bool) : Nat := if second then 258 else 129
def sid (second : Bool) (i : Nat) : Nat := if second then 129+i else i

theorem index_bounds (i : Nat) (h : i ∈ indices) : 0 < i ∧ i ≤ 129 := by
  have hall : indices.all (fun j => decide (0 < j ∧ j ≤ 129)) = true := by decide
  exact of_decide_eq_true (List.all_eq_true.mp hall i h)

structure PrContext where
  T : Tiling
  legal : RegisteredLegal T
  x : Pose
  a : Pose
  hx : T x
  ha : a ∈ children
  good : GoodActualRole T x a
  hc : T (compose x (relative a centre))

def PrContext.s (C : PrContext) := relative C.a centre
def PrContext.y (C : PrContext) := compose C.x C.s
def PrContext.root (C : PrContext) (side : Bool) : Pose := if side then C.y else C.x

noncomputable def prAssign (C : PrContext) (second : Bool) (flag : Nat) (i : Nat) : Bool :=
  if i ≤ 129 then actualAssign C.T C.x nb i
  else if second && i ≤ 258 then actualAssign C.T C.y nb (i-129)
  else decide (i = flag)

theorem prAssign_side (C : PrContext) (second side : Bool) (flag i : Nat)
    (hi : i ∈ indices) (hs : side = false ∨ second = true) :
    prAssign C second flag (sid side i) = actualAssign C.T (C.root side) nb i := by
  have hb := index_bounds i hi
  cases side with
  | false => simp [prAssign,sid,PrContext.root,hb.2]
  | true =>
    have h : second = true := hs.resolve_left (by decide)
    simp [prAssign,sid,PrContext.root,h,show ¬ 129+i ≤ 129 by omega,show 129+i ≤ 258 by omega]

theorem prAssign_flag (C : PrContext) (second : Bool) (flag j : Nat) (hj : nmax second < j) :
    prAssign C second flag j = decide (j = flag) := by
  cases second
  · simp [nmax] at hj
    simp [prAssign,show ¬ j ≤ 129 by omega]
  · simp [nmax] at hj
    simp [prAssign,show ¬ j ≤ 129 by omega,show ¬ j ≤ 258 by omega]

structure PrTarget (C : PrContext) (second : Bool) where
  flag : Nat
  z : Pose
  flagHigh : nmax second < flag
  missingLeft : ¬ (registeredRules C.T).observed C.x (compose C.x z)
  missingRight : ¬ (registeredRules C.T).observed C.y (compose C.x z)

def inSide (side : Bool) (z : Pose) (i : Nat) : Pose := if side then compose z (nb i) else nb i

theorem PrContext.actualSide (C : PrContext) (second side : Bool) (flag i : Nat)
    (hi : i ∈ indices) (hs : side = false ∨ second = true)
    (h : prAssign C second flag (sid side i) = true) :
    C.T (compose (C.root side) (nb i)) := by
  rw [prAssign_side C second side flag i hi hs] at h
  exact (actualAssign_true _ _ _ _).mp h

theorem PrContext.rootActual (C : PrContext) (side : Bool) : C.T (C.root side) := by
  cases side
  · exact C.hx
  · exact C.hc

theorem PrContext.worldSide (C : PrContext) (side : Bool) (i : Nat) :
    compose (C.root side) (nb i) = compose C.x (inSide side C.s i) := by
  cases side
  · rfl
  · exact pose_assoc C.x C.s (nb i) (goodFrame_of_proper _ (C.legal.orientation _ C.hx))

theorem PrTarget.noSupply {C : PrContext} {second : Bool} (t : PrTarget C second)
    (side : Bool) (i : Nat) (hi : i ∈ indices) (hs : side = false ∨ second = true)
    (he : inSide side C.s i = t.z) : prAssign C second t.flag (sid side i) = false := by
  cases h : prAssign C second t.flag (sid side i) with
  | false => rfl
  | true =>
    have ha := C.actualSide second side t.flag i hi hs h
    have ho := observed_listed C.T (C.root side) (nb i) (C.legal.orientation _ (C.rootActual side)) (nb_mem i hi) ha
    rw [C.worldSide side i,he] at ho
    cases side
    · exact False.elim (t.missingLeft ho)
    · exact False.elim (t.missingRight ho)

structure PrClause (a : Pose) (second : Bool) (targets : List (Nat × Pose)) where
  lits : List Int
  sound : ∀ C : PrContext, C.a = a → ∀ t : PrTarget C second,
    (t.flag,t.z) ∈ targets → ClauseSat (prAssign C second t.flag) lits

theorem sid_pos (i : Nat) (hi : 0 < i) (side : Bool) : 0 < sid side i := by cases side <;> simp [sid,hi] <;> omega

theorem negative_unit_sat (a : Nat → Bool) (i : Nat) (hi : 0 < i) (h : a i = false) :
    ClauseSat a [negLit i] := ⟨negLit i,by simp,negative_lit hi h⟩

def PrClause.hit (a : Pose) (second : Bool) (targets : List (Nat × Pose))
    (side : Bool) (hs : side = false ∨ second = true) (e : CheckedHit)
    (hids : e.val.2.all (fun i => indices.contains i) = true) : PrClause a second targets where
  lits := positiveClause (e.val.2.map (sid side))
  sound := by
    intro C _ t _
    have h := hit_sound _ _ e.property
    obtain ⟨r,hr,ha,hc⟩ := actual_normalized_cover C.legal (C.root side) (C.rootActual side) e.val.1 h.1
    obtain ⟨i,hi,hp,he⟩ := h.2 r hr hc
    have hj := List.contains_iff_mem.mp (List.all_eq_true.mp hids i hi)
    apply positive_clause_sat
    refine ⟨sid side i,List.mem_map.mpr ⟨i,hi,rfl⟩,sid_pos i hp side,?_⟩
    rw [prAssign_side C second side t.flag i hj hs]
    exact (actualAssign_true _ _ _ _).mpr (he.symm ▸ ha)

def PrClause.conflict (a : Pose) (second : Bool) (targets : List (Nat × Pose))
    (side : Bool) (hs : side = false ∨ second = true) (e : CheckedConflict) : PrClause a second targets where
  lits := [negLit (sid side e.val.1),negLit (sid side e.val.2.1)]
  sound := by
    intro C _ t _
    have h := conflict_sound _ _ e.val.2.2 e.property
    have hidx := e.property
    simp only [conflictCheck,Bool.and_eq_true,List.contains_iff_mem] at hidx
    apply negative_pair_sat _ _ _ (sid_pos _ h.1 side) (sid_pos _ h.2.1 side)
    intro hboth
    have hl := actual_normalized_compatible C.legal (C.root side) (nb e.val.1) (nb e.val.2.1)
      (C.rootActual side) h.2.2.1
      (C.actualSide second side t.flag _ hidx.1.1.1 hs hboth.1)
      (C.actualSide second side t.flag _ hidx.1.1.2 hs hboth.2)
    rw [h.2.2.2] at hl
    contradiction

def PrClause.bad (a : Pose) (second : Bool) (targets : List (Nat × Pose))
    (e : BadEntry) (he : e.check a = true) : PrClause a second targets where
  lits := [negLit e.id]
  sound := by
    intro C hca t _
    have h := he
    simp only [BadEntry.check,Bool.and_eq_true,List.contains_iff_mem] at h
    have hs := h.1.1.1
    apply negative_unit_sat _ _ (index_bounds _ hs).1
    cases e' : prAssign C second t.flag e.id with
    | false => rfl
    | true =>
      have he'' : sid false e.id = e.id := rfl
      have ha := C.actualSide second false t.flag e.id hs (Or.inl rfl) (he'' ▸ e')
      have hb := e.sound a (hca ▸ C.ha) he
      obtain ⟨hm,b,hb,hfalse⟩ := hb
      have htrue := C.good (nb e.id) hm ha b hb
      rw [hca,hfalse] at htrue
      contradiction

def PrClause.cross (a : Pose) (targets : List (Nat × Pose))
    (i j : Nat) (hi : i ∈ indices) (hj : j ∈ indices) (cert : CheckedRoot)
    (he : cert.val.pose = relative (nb i) (compose (relative a centre) (nb j)))
    (hf : cert.val.result = false) : PrClause a true targets where
  lits := [negLit i,negLit (129+j)]
  sound := by
    intro C hca t _
    apply negative_pair_sat _ _ _ (index_bounds _ hi).1 (by omega)
    intro hboth
    have hl := C.actualSide true false t.flag i hi (Or.inl rfl) hboth.1
    have hr := C.actualSide true true t.flag j hj (Or.inr rfl) hboth.2
    rw [C.worldSide true j] at hr
    change C.T (compose C.x (compose C.s (nb j))) at hr
    have hbad := (certified_pair (List.all_eq_true.mp contact_frames _ (nb_mem i hi)) cert.val cert.property he).trans hf
    have hgood := actual_normalized_compatible C.legal C.x (nb i) (compose C.s (nb j)) C.hx (nb_mem i hi) hl hr
    rw [PrContext.s,hca,hbad] at hgood
    contradiction

def PrClause.unit (a : Pose) (targets : List (Nat × Pose)) (side : Bool) (i : Nat)
    (hi : i ∈ indices)
    (he : inSide side (relative a centre) i = if side then root else relative a centre) : PrClause a true targets where
  lits := [Int.ofNat (sid side i)]
  sound := by
    intro C hca t _
    refine ⟨Int.ofNat (sid side i),by simp,positive_lit (sid_pos i (index_bounds _ hi).1 side) ?_⟩
    rw [prAssign_side C true side t.flag i hi (Or.inr rfl)]
    apply (actualAssign_true _ _ _ _).mpr
    rw [C.worldSide side i,PrContext.s,hca,he]
    cases side
    · change C.T (compose C.x (relative a centre))
      rw [← hca]; exact C.hc
    · change C.T (compose C.x root)
      rw [pose_right_identity C.x (goodFrame_of_proper _ (C.legal.orientation _ C.hx))]
      exact C.hx

def PrClause.missing (a : Pose) (second : Bool) (targets : List (Nat × Pose))
    (flag : Nat) (hf : nmax second < flag) (side : Bool) (hs : side = false ∨ second = true)
    (i : Nat) (hi : i ∈ indices)
    (he : targets.all (fun p => p.1 != flag || p.2 == inSide side (relative a centre) i) = true) : PrClause a second targets where
  lits := [negLit flag,negLit (sid side i)]
  sound := by
    intro C hca t ht
    apply negative_pair_sat _ _ _ (by cases second <;> simp [nmax] at hf <;> omega) (sid_pos i (index_bounds _ hi).1 side)
    intro hboth
    rw [prAssign_flag C second t.flag flag hf] at hboth
    have eq : flag = t.flag := of_decide_eq_true hboth.1
    have hp := List.all_eq_true.mp he (t.flag,t.z) ht
    simp [eq] at hp
    have hn : inSide side C.s i = t.z := by rw [PrContext.s,hca,← hp]
    have hfalse := t.noSupply side i hi hs hn
    rw [hfalse] at hboth
    exact Bool.noConfusion hboth.2

def PrClause.some (a : Pose) (second : Bool) (targets : List (Nat × Pose)) (flags : List Nat)
    (hf : targets.all (fun p => flags.contains p.1) = true) : PrClause a second targets where
  lits := positiveClause flags
  sound := by
    intro C _ t ht
    apply positive_clause_sat
    refine ⟨t.flag,List.contains_iff_mem.mp (List.all_eq_true.mp hf _ ht),?_,?_⟩
    · have hh := t.flagHigh
      cases second <;> simp [nmax] at hh <;> omega
    · rw [prAssign_flag C second t.flag t.flag t.flagHigh]
      simp

theorem prCase (a : Pose) (second : Bool) (targets : List (Nat × Pose))
    (clauses : List (PrClause a second targets))
    (hu : ∀ assignment, ¬ FormulaSat assignment (clauses.map PrClause.lits))
    (C : PrContext) (hca : C.a = a) (t : PrTarget C second) (ht : (t.flag,t.z) ∈ targets) : False := by
  apply hu (prAssign C second t.flag)
  intro cl hcl
  obtain ⟨c,_,rfl⟩ := List.mem_map.mp hcl
  exact c.sound C hca t ht

def PrCoverageCheck (a : Pose) (second : Bool) (targets : List (Nat × Pose)) : Bool :=
  children.all (fun b => relative a b == root || relative a b == relative a centre ||
    targets.any (fun p => p.2 == relative a b && nmax second < p.1))

def PrPresent (a : Pose) : Prop :=
  ∀ C : PrContext, C.a = a → ∀ b, b ∈ children →
    compose C.x (relative C.a b) = C.x ∨ compose C.x (relative C.a b) = C.y ∨
    (registeredRules C.T).observed C.x (compose C.x (relative C.a b)) ∨
    (registeredRules C.T).observed C.y (compose C.x (relative C.a b))

theorem prCase_present (a : Pose) (second : Bool) (targets : List (Nat × Pose))
    (clauses : List (PrClause a second targets))
    (hu : ∀ assignment, ¬ FormulaSat assignment (clauses.map PrClause.lits))
    (hc : PrCoverageCheck a second targets = true) : PrPresent a := by
  classical
  intro C hca b hb
  have hh := List.all_eq_true.mp hc b hb
  simp only [Bool.or_eq_true,beq_iff_eq,List.any_eq_true,Bool.and_eq_true,decide_eq_true_eq] at hh
  rcases hh with (hr|hy)|⟨p,hp,he,hh⟩
  · left
    rw [hca,hr,pose_right_identity C.x (goodFrame_of_proper _ (C.legal.orientation _ C.hx))]
  · right; left
    rw [hca,hy]
    simp [PrContext.y,PrContext.s,hca]
  · right; right
    by_cases hL : (registeredRules C.T).observed C.x (compose C.x (relative C.a b))
    · exact Or.inl hL
    · by_cases hR : (registeredRules C.T).observed C.y (compose C.x (relative C.a b))
      · exact Or.inr hR
      · exfalso
        let t : PrTarget C second := ⟨p.1,relative C.a b,hh,hL,hR⟩
        apply prCase a second targets clauses hu C hca t
        change (p.1,relative C.a b) ∈ targets
        rw [hca,← he]
        exact hp

theorem registered_Pr_from_roles (all : ∀ a, a ∈ children → PrPresent a)
    {T : Tiling} (h : RegisteredLegal T) :
    ∀ x p, T x → F129.Compatible (registeredRules T) x p →
      T ((registeredRules T).center p) → ∀ y, (registeredRules T).child p y →
        y = x ∨ y = (registeredRules T).center p ∨
        (registeredRules T).observed x y ∨ (registeredRules T).observed ((registeredRules T).center p) y := by
  intro x p hx hp hc y hy
  obtain ⟨a,ha,hax⟩ := List.mem_map.mp hp.1
  change compose p.val a = x at hax
  have hparent : parentFor x a (h.orientation x hx) ha = p := by
    apply Subtype.ext
    change parentFrom x a = p.val
    rw [← hax,parent_of_observed_child p a ha]
  have hg := (compatible_role_iff h x a hx ha).mp (hparent.symm ▸ hp)
  have eq : compose p.val centre = compose x (relative a centre) := by
    rw [← hparent]
    exact role_child x a centre (h.orientation x hx)
  change T (compose p.val centre) at hc
  rw [eq] at hc
  let C : PrContext := ⟨T,h,x,a,hx,ha,hg,hc⟩
  obtain ⟨b,hb,hyb⟩ := List.mem_map.mp hy
  change compose p.val b = y at hyb
  have eqb : compose p.val b = compose x (relative a b) := by
    rw [← hparent]
    exact role_child x a b (h.orientation x hx)
  change y = x ∨ y = compose p.val centre ∨ (registeredRules T).observed x y ∨ (registeredRules T).observed (compose p.val centre) y
  rw [← hyb,eqb,eq]
  exact all a ha C rfl b hb

#print axioms PrTarget.noSupply
#print axioms PrClause.hit
#print axioms PrClause.conflict
#print axioms PrClause.bad
#print axioms PrClause.cross
#print axioms PrClause.unit
#print axioms PrClause.missing
#print axioms PrClause.some
#print axioms prCase
#print axioms prCase_present
#print axioms registered_Pr_from_roles
end F129.Geometry
