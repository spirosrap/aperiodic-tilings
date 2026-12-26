import Inflation
set_option warningAsError true
set_option maxRecDepth 8192
namespace F129.Geometry

def seed : Tiling := fun p => p = root
def recenter : Point := ⟨-2,-2,-2,-2⟩
def grow (T : Tiling) : Tiling := translate recenter (inflate (inflate T))
def patches : Nat → Tiling
  | 0 => seed
  | n+1 => grow (patches n)

theorem seed_legal : PatchLegal seed := by
  constructor
  · intro p hp; change p = root at hp; subst p; decide
  · intro p q hp hq; change p = root at hp; change q = root at hq; subst p; subst q; decide

theorem grow_legal {T : Tiling} (h : PatchLegal T) : PatchLegal (grow T) := translate_legal _ (inflate_legal (inflate_legal h))

theorem patches_legal (n : Nat) : PatchLegal (patches n) := by
  induction n with
  | zero => exact seed_legal
  | succ n ih => exact grow_legal ih

theorem grow_mono {T S : Tiling} (h : ∀ p, T p → S p) : ∀ p, grow T p → grow S p :=
  translate_mono _ (inflate_mono (inflate_mono h))

theorem seed_in_grow : ∀ x, seed x → grow seed x := by
  intro x hx
  change x = root at hx
  subst x
  let inner : Pose := ⟨identity,⟨2,2,2,2⟩⟩
  refine ⟨inner,⟨centre,⟨root,rfl,centre,by decide,by decide⟩,root,by decide,by decide⟩,by decide⟩

theorem patches_nested (n : Nat) : ∀ p, patches n p → patches (n+1) p := by
  induction n with
  | zero => exact seed_in_grow
  | succ n ih => exact grow_mono ih

theorem patches_mono {n m : Nat} (h : n ≤ m) : ∀ p, patches n p → patches m p := by
  induction h with
  | refl => exact fun _ h => h
  | step _ ih => exact fun p hp => patches_nested _ p (ih p hp)

def InBox (n : Nat) (z : Point) : Prop :=
  -((n : Int)) ≤ z.x ∧ z.x ≤ (n : Int) ∧ -((n : Int)) ≤ z.y ∧ z.y ≤ (n : Int) ∧
  -((n : Int)) ≤ z.z ∧ z.z ≤ (n : Int) ∧ -((n : Int)) ≤ z.w ∧ z.w ≤ (n : Int)

def boxPreimage (z : Point) : Point := ⟨(z.x+2)/4,(z.y+2)/4,(z.z+2)/4,(z.w+2)/4⟩
def unshiftedCell (z : Point) : Point := (gridCell z).val.add ⟨4,4,4,4⟩

theorem boxPreimage_in (n : Nat) (z : Point) (h : InBox (n+1) z) : InBox n (boxPreimage z) := by
  simp only [InBox,boxPreimage] at h ⊢
  simp only [Int.natCast_succ] at h
  omega

theorem unshifted_odd (z : Point) : OddPoint (unshiftedCell z) := by
  simp only [OddPoint,unshiftedCell,gridCell,Point.add]
  omega

theorem double_coarse (z : Point) : coarseCell zero (coarseCell zero (unshiftedCell z)) = (gridCell (boxPreimage z)).val := by
  cases z
  simp only [coarseCell,zero,unshiftedCell,gridCell,Point.add,boxPreimage,Point.mk.injEq]
  omega

theorem grow_covers {T : Tiling} (h : PatchLegal T) (z : Point)
    (hc : Covered T (gridCell (boxPreimage z)).val) : Covered (grow T) (gridCell z).val := by
  let fine := unshiftedCell z
  let mid := coarseCell zero fine
  have hf : fine ∈ expand zero mid := fine_has_coarse zero fine (unshifted_odd z)
  have hm : mid ∈ expand zero (coarseCell zero mid) := fine_has_coarse _ _ (coarseCell_odd _ _)
  have he : coarseCell zero mid = (gridCell (boxPreimage z)).val := double_coarse z
  have coveredMid := inflate_covers h _ mid (he.symm ▸ hc) hm
  have coveredFine := inflate_covers (inflate_legal h) mid fine coveredMid hf
  have result := translate_covers recenter fine coveredFine
  have e : fine.add (recenter.scale 2) = (gridCell z).val := by
    cases z
    simp [fine,unshiftedCell,recenter,gridCell,Point.add,Point.scale]
    omega
  rw [e] at result
  exact result

theorem patches_cover_box (n : Nat) (z : Point) (hz : InBox n z) : Covered (patches n) (gridCell z).val := by
  induction n generalizing z with
  | zero =>
    have e : z = zero := by cases z; simp only [InBox,Int.ofNat_zero,zero,Point.mk.injEq] at hz ⊢; omega
    subst z
    exact ⟨root,rfl,by decide⟩
  | succ n ih =>
    exact grow_covers (patches_legal n) z (ih (boxPreimage z) (boxPreimage_in n z hz))

def infiniteF129 : Tiling := fun p => ∃ n, patches n p

theorem infiniteF129_legal : RegisteredLegal infiniteF129 := by
  constructor
  · intro p hp
    obtain ⟨n,hn⟩ := hp
    exact (patches_legal n).orientation p hn
  · intro c
    obtain ⟨z,hz⟩ := gridCell_surj c
    let n := z.x.natAbs + z.y.natAbs + z.z.natAbs + z.w.natAbs
    have hbox : InBox n z := by
      simp only [InBox,n,Int.natCast_add]
      have h1 := Int.natAbs_eq z.x
      have h2 := Int.natAbs_eq z.y
      have h3 := Int.natAbs_eq z.z
      have h4 := Int.natAbs_eq z.w
      omega
    obtain ⟨p,hp,hc⟩ := patches_cover_box n z hbox
    exact ⟨p,⟨n,hp⟩,hz ▸ hc⟩
  · intro p q hp hq
    obtain ⟨n,hn⟩ := hp
    obtain ⟨m,hm⟩ := hq
    exact (patches_legal (max n m)).pairwise p q (patches_mono (Nat.le_max_left _ _) p hn) (patches_mono (Nat.le_max_right _ _) q hm)

/-- Fully checked marked, registered four-dimensional F129 aperiodicity:
    at least one legal infinite tiling exists, and every legal tiling has
    only the zero translational period. This is not a geometric unmarked
    monotile realization; no such assertion is made here. -/
theorem F129_marked_aperiodic :
    (∃ T : Tiling, RegisteredLegal T) ∧
    (∀ T : Tiling, RegisteredLegal T → ∀ t, Period T t → t = zero) :=
  ⟨⟨infiniteF129,infiniteF129_legal⟩,fun _ h t hp => F129_no_nonzero_period h t hp⟩

#print axioms seed_in_grow
#print axioms patches_cover_box
#print axioms infiniteF129_legal
#print axioms F129_marked_aperiodic
end F129.Geometry
