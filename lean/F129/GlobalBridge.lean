import Std

set_option warningAsError true

/-!
  An abstract marked-hierarchy proof. This is intentionally not a proof that the
  concrete F129 atlas satisfies the finite hypotheses. No physical geometry claim.
-/
namespace F129

universe u v w

structure LocalRules (Tile : Type u) (Parent : Type v) (Cell : Type w) where
  present : Tile → Prop
  child : Parent → Tile → Prop
  center : Parent → Tile
  owns : Tile → Cell → Prop
  exposed : Tile → Cell → Prop
  observed : Tile → Tile → Prop
  fits : Tile → Tile → Prop

variable {Tile : Type u} {Parent : Type v} {Cell : Type w}

def Compatible (L : LocalRules Tile Parent Cell) (x : Tile) (p : Parent) : Prop :=
  L.child p x ∧ ∀ z, L.child p z → ∀ y, L.observed x y → L.fits z y

def Complete (L : LocalRules Tile Parent Cell) (p : Parent) : Prop :=
  ∀ y, L.child p y → L.present y

structure LocalHypotheses (L : LocalRules Tile Parent Cell) : Prop where
  owned : ∀ c, ∃ y, L.present y ∧ L.owns y c
  observedPresent : ∀ x y, L.present x → L.observed x y → L.present y
  exposedObserved : ∀ x y c, L.present x → L.present y →
    L.exposed x c → L.owns y c → L.observed x y
  presentFit : ∀ x y, L.present x → L.present y → L.fits x y
  fitSameCell : ∀ x y c, L.fits x y → L.owns x c → L.owns y c → x = y
  centerChild : ∀ p, L.child p (L.center p)
  centerSocket : ∀ p x, L.child p x → x ≠ L.center p →
    ∃ c, L.exposed x c ∧ L.owns (L.center p) c
  uniqueCompatible : ∀ x, L.present x →
    ∃ p, Compatible L x p ∧ ∀ q, Compatible L x q → q = p
  presence : ∀ x p, L.present x → Compatible L x p → L.present (L.center p) →
    ∀ y, L.child p y →
      y = x ∨ y = L.center p ∨ L.observed x y ∨ L.observed (L.center p) y

theorem compatible_center_present
    {L : LocalRules Tile Parent Cell} (H : LocalHypotheses L)
    {x : Tile} {p : Parent} (hx : L.present x) (hp : Compatible L x p) :
    L.present (L.center p) := by
  by_cases heq : x = L.center p
  · simpa [← heq] using hx
  · obtain ⟨c, he, hc⟩ := H.centerSocket p x hp.1 heq
    obtain ⟨y, hy, ho⟩ := H.owned c
    have hob := H.exposedObserved x y c hx hy he ho
    have hf := hp.2 (L.center p) (H.centerChild p) y hob
    have hm := H.fitSameCell (L.center p) y c hf hc ho
    rw [hm]
    exact hy

theorem compatible_complete
    {L : LocalRules Tile Parent Cell} (H : LocalHypotheses L)
    {x : Tile} {p : Parent} (hx : L.present x) (hp : Compatible L x p) :
    Complete L p := by
  have hc := compatible_center_present H hx hp
  intro y hy
  rcases H.presence x p hx hp hc y hy with h | h | h | h
  · simpa [h] using hx
  · simpa [h] using hc
  · exact H.observedPresent x y hx h
  · exact H.observedPresent (L.center p) y hc h

theorem complete_compatible
    {L : LocalRules Tile Parent Cell} (H : LocalHypotheses L)
    {x : Tile} {p : Parent} (hp : Complete L p) (hx : L.child p x) :
    Compatible L x p := by
  refine ⟨hx, ?_⟩
  intro z hz y hy
  exact H.presentFit z y (hp z hz) (H.observedPresent x y (hp x hx) hy)

/-- Every actual tile lies in exactly one *complete* parent. -/
theorem unique_complete_parent
    {L : LocalRules Tile Parent Cell} (H : LocalHypotheses L)
    (x : Tile) (hx : L.present x) :
    ∃ p, Complete L p ∧ L.child p x ∧
      ∀ q, Complete L q → L.child q x → q = p := by
  obtain ⟨p, hp, hu⟩ := H.uniqueCompatible x hx
  refine ⟨p, compatible_complete H hx hp, hp.1, ?_⟩
  intro q hq hqx
  exact hu q (complete_compatible H hq hqx)

/-- Complete parents sharing an actual child must coincide. -/
theorem complete_parents_disjoint_or_equal
    {L : LocalRules Tile Parent Cell} (H : LocalHypotheses L)
    {p q : Parent} (hp : Complete L p) (hq : Complete L q)
    {x : Tile} (hx : L.child p x) (hy : L.child q x) : p = q := by
  obtain ⟨r, _, _, hu⟩ := unique_complete_parent H x (hp x hx)
  exact (hu p hp hx).trans (hu q hq hy).symm

abbrev Vec := Fin 4 → Int

def EvenDiff (a b : Vec) : Prop := ∀ i, ∃ m : Int, b i = a i + 2*m

theorem evenDiff_refl (a : Vec) : EvenDiff a a := by
  intro i
  exact ⟨0, by omega⟩

theorem evenDiff_trans {a b c : Vec} (h₁ : EvenDiff a b) (h₂ : EvenDiff b c) :
    EvenDiff a c := by
  intro i
  obtain ⟨m, hm⟩ := h₁ i
  obtain ⟨n, hn⟩ := h₂ i
  exact ⟨m+n, by omega⟩

/-- Integer evenness in the local frame implies world-anchor congruence.
    Only the signed coordinate-permutation action is used here. -/
theorem even_world_difference (a b localOffset : Vec)
    (axis : Fin 4 → Fin 4) (sign : Fin 4 → Int)
    (signOK : ∀ i, sign i = 1 ∨ sign i = -1)
    (coordinates : ∀ i, b i = a i + sign i * localOffset (axis i))
    (localEven : ∀ i, ∃ k : Int, localOffset i = 2*k) :
    EvenDiff a b := by
  intro i
  obtain ⟨k, hk⟩ := localEven (axis i)
  have h := coordinates i
  rcases signOK i with hs | hs
  · refine ⟨k, ?_⟩
    rw [hs, hk] at h
    omega
  · refine ⟨-k, ?_⟩
    rw [hs, hk] at h
    omega

inductive Walk {A : Type u} (edge : A → A → Prop) (a : A) : A → Prop
  | nil : Walk edge a a
  | snoc {b c : A} : Walk edge a b → edge b c → Walk edge a c

theorem evenDiff_of_walk {A : Type u} (edge : A → A → Prop) (anchor : A → Vec)
    (evenEdge : ∀ a b, edge a b → EvenDiff (anchor a) (anchor b))
    {a b : A} (path : Walk edge a b) :
    EvenDiff (anchor a) (anchor b) := by
  induction path with
  | nil => exact evenDiff_refl _
  | snoc _ e ih => exact evenDiff_trans ih (evenEdge _ _ e)

/-- Project a cell walk to a parent walk, allowing steps within the same
    parent to collapse. The geometry must justify same-owner or contact
    for each adjacent pair of cells. -/
theorem projected_walk {Cell : Type u} {A : Type v}
    (neighbour : Cell → Cell → Prop) (edge : A → A → Prop) (owner : Cell → A)
    (step : ∀ c d, neighbour c d → owner c = owner d ∨ edge (owner c) (owner d))
    {c d : Cell} (path : Walk neighbour c d) :
    Walk edge (owner c) (owner d) := by
  induction path with
  | nil => exact Walk.nil
  | @snoc b e _ h ih =>
    rcases step b e h with heq | hedge
    · rw [← heq]
      exact ih
    · exact Walk.snoc ih hedge

/-- A connected parent contact graph with even relative translations has one
    common residue vector, not necessarily the zero vector. -/
theorem common_phase {A : Type u} (edge : A → A → Prop) (anchor : A → Vec)
    (root : A)
    (connected : ∀ p, Walk edge root p)
    (evenEdge : ∀ a b, edge a b → EvenDiff (anchor a) (anchor b)) :
    ∃ r : Vec, (∀ i, 0 ≤ r i ∧ r i < 2) ∧
      ∀ p, ∃ k : Vec, ∀ i, anchor p i = r i + 2*k i := by
  refine ⟨fun i => (anchor root i) % 2, ?_, ?_⟩
  · intro i
    change 0 ≤ anchor root i % 2 ∧ anchor root i % 2 < 2
    omega
  · intro p
    refine ⟨fun i => (anchor p i - (anchor root i)%2)/2, ?_⟩
    intro i
    have h := evenDiff_of_walk edge anchor evenEdge (connected p)
    obtain ⟨m, hm⟩ := h i
    change anchor p i = anchor root i % 2 + 2 * ((anchor p i - anchor root i % 2)/2)
    omega

/-- The translated complete-parent predicate is invariant under a period of
    the actual tiles, provided the child membership relation transforms
    equivariantly. Surjectivity is the inverse-translation property. -/
theorem complete_parent_translation
    {L : LocalRules Tile Parent Cell} (shiftT : Tile → Tile)
    (shiftP : Parent → Parent)
    (onto : ∀ y, ∃ x, shiftT x = y)
    (tilePeriod : ∀ x, L.present x ↔ L.present (shiftT x))
    (childCovariant : ∀ p x, L.child p x ↔ L.child (shiftP p) (shiftT x))
    (p : Parent) : Complete L p ↔ Complete L (shiftP p) := by
  constructor
  · intro hp y hy
    obtain ⟨x, hx⟩ := onto y
    have hchild := (childCovariant p x).mpr (by simpa [hx] using hy)
    have hpres := (tilePeriod x).mp (hp x hchild)
    simpa [hx] using hpres
  · intro hp x hx
    exact (tilePeriod x).mpr (hp (shiftT x) ((childCovariant p x).mp hx))

def vadd (a b : Vec) : Vec := fun i => a i + b i
def normalize (r k : Vec) : Vec := fun i => r i + 2*k i
def PositionPeriod {Frame : Type u} (P : Frame → Vec → Prop) (t : Vec) : Prop :=
  ∀ g a, P g a ↔ P g (vadd a t)
def Normalized {Frame : Type u} (P : Frame → Vec → Prop) (r : Vec)
    (g : Frame) (k : Vec) : Prop := P g (normalize r k)

/-- Period preservation at the rescaling step, once complete parents have
    a common phase and their marked-pose predicate is translation invariant.
    No premise that the original period is even is assumed. -/
theorem normalized_period_halves {Frame : Type u} (P : Frame → Vec → Prop)
    (r t : Vec) (nonempty : ∃ g a, P g a)
    (phase : ∀ g a, P g a → ∃ k, a = normalize r k)
    (period : PositionPeriod P t) :
    ∃ w, (∀ i, t i = 2*w i) ∧ PositionPeriod (Normalized P r) w := by
  obtain ⟨g, a, ha⟩ := nonempty
  obtain ⟨k, hk⟩ := phase g a ha
  obtain ⟨l, hl⟩ := phase g (vadd a t) ((period g a).mp ha)
  let w : Vec := fun i => l i - k i
  have he : ∀ i, t i = 2*w i := by
    intro i
    have hki := congrFun hk i
    have hli := congrFun hl i
    change a i = r i + 2*k i at hki
    change a i + t i = r i + 2*l i at hli
    change t i = 2*(l i - k i)
    omega
  refine ⟨w, he, ?_⟩
  intro f b
  have eq : vadd (normalize r b) t = normalize r (vadd b w) := by
    funext i
    have hi := he i
    change r i + 2*b i + t i = r i + 2*(b i + w i)
    omega
  change P f (normalize r b) ↔ P f (normalize r (vadd b w))
  rw [← eq]
  exact period f (normalize r b)

/-- Once the normalized quotient has a period half the original one, iterating
    this property forces every period to be zero. The geometric proof that
    each quotient is legal and preserves periods is a separate obligation. -/
theorem no_nonzero_period_of_halving {S : Type u}
    (Period : S → Vec → Prop)
    (halve : ∀ s v, Period s v →
      ∃ s' w, Period s' w ∧ ∀ i, v i = 2*w i)
    {s : S} {v : Vec} (hv : Period s v) : v = fun _ => 0 := by
  have lower : ∀ n : Nat, ∀ s v i, Period s v → v i ≠ 0 → n ≤ (v i).natAbs := by
    intro n
    induction n with
    | zero =>
      intro s v i hp hn
      exact Nat.zero_le _
    | succ n ih =>
      intro s v i hp hn
      obtain ⟨s', w, hw, he⟩ := halve s v hp
      have hwn : w i ≠ 0 := by
        intro hz
        apply hn
        simp [he i, hz]
      have hlow := ih s' w i hw hwn
      have hpos : 0 < (w i).natAbs := by
        omega
      have ha : (v i).natAbs = 2 * (w i).natAbs := by
        rw [he i, Int.natAbs_mul]
        rfl
      omega
  funext i
  change v i = 0
  by_cases h : v i = 0
  · exact h
  · have bad := lower ((v i).natAbs+1) s v i hv h
    omega

/-- Combined abstract implication for an arbitrary class S of legal tilings.
    The next state must be an actual legal tiling of the same rule system,
    represented here by its normalized complete-parent predicate.

    Finite geometry must separately prove:
      * the construction of ParentPose and its nonemptiness from LocalRules;
      * connectedness / even relative translations (C1) giving phase;
      * translation invariance of the parent predicate;
      * the normalized parent's covers, marking and contact legality.

    S is not asserted nonempty; that existence proof is a separate step.
-/
theorem marked_aperiodic_of_legal_coarsening {S : Type u} {Frame : Type v}
    (TilePose ParentPose : S → Frame → Vec → Prop)
    (residue : S → Vec) (next : S → S)
    (parentNonempty : ∀ s, ∃ g a, ParentPose s g a)
    (parentPhase : ∀ s g a, ParentPose s g a → ∃ k, a = normalize (residue s) k)
    (parentPeriod : ∀ s t, PositionPeriod (TilePose s) t →
      PositionPeriod (ParentPose s) t)
    (quotient : ∀ s g k, TilePose (next s) g k ↔ Normalized (ParentPose s) (residue s) g k)
    {s : S} {t : Vec} (period : PositionPeriod (TilePose s) t) :
    t = fun _ => 0 := by
  let per : S → Vec → Prop := fun s z => PositionPeriod (TilePose s) z
  apply no_nonzero_period_of_halving per ?_ period
  intro x v hv
  obtain ⟨w, hw, hn⟩ := normalized_period_halves (ParentPose x) (residue x) v
    (parentNonempty x) (parentPhase x) (parentPeriod x v hv)
  refine ⟨next x, w, ?_, hw⟩
  intro g k
  exact (quotient x g k).trans ((hn g k).trans (quotient x g (vadd k w)).symm)

example : EvenDiff (fun _ => 1) (fun _ => 5) := by
  intro i
  exact ⟨2, rfl⟩

example : ¬ EvenDiff (fun _ => 1) (fun _ => 2) := by
  intro h
  obtain ⟨k, hk⟩ := h 0
  change (2 : Int) = 1 + 2*k at hk
  omega

#print axioms compatible_center_present
#print axioms unique_complete_parent
#print axioms complete_parents_disjoint_or_equal
#print axioms even_world_difference
#print axioms projected_walk
#print axioms common_phase
#print axioms complete_parent_translation
#print axioms normalized_period_halves
#print axioms no_nonzero_period_of_halving
#print axioms marked_aperiodic_of_legal_coarsening

end F129
