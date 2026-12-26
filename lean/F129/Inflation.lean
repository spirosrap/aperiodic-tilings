import Period
set_option warningAsError true
set_option maxRecDepth 8192
namespace F129.Geometry

theorem coarse_neighbour (r x d : Point) (hd : d ∈ dirs) :
    coarseCell r (x.add d) = coarseCell r x ∨ coarseCell r (x.add d) = (coarseCell r x).add d := by
  simp only [dirs,List.mem_cons,List.not_mem_nil,or_false] at hd
  rcases hd with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> cases r <;> cases x <;>
    simp only [coarseCell,Point.add,Point.mk.injEq] <;> omega

theorem parent_disjoint_of_coarse (r : Point) (p q : Pose) (hp : proper p.g = true) (hq : proper q.g = true)
    (h : ¬ ∃ c, c ∈ cells p ∧ c ∈ cells q) : ¬ ∃ x, x ∈ parentCells (lift r p) ∧ x ∈ parentCells (lift r q) := by
  rintro ⟨x,hx,hy⟩
  obtain ⟨c,hc,hcx⟩ := (parent_expansion r p hp x).mp hx
  obtain ⟨d,hd,hdx⟩ := (parent_expansion r q hq x).mp hy
  have he := coarse_of_expansion r c x (every_cell_odd _ (goodFrame_of_proper _ hp) _ hc) hcx
  have hf := coarse_of_expansion r d x (every_cell_odd _ (goodFrame_of_proper _ hq) _ hd) hdx
  exact h ⟨c,hc,(hf.symm.trans he) ▸ hd⟩

theorem coarse_panel_of_fine (r : Point) (p q : Pose) (hp : proper p.g = true) (hq : proper q.g = true)
    (h : ¬ ∃ c, c ∈ cells p ∧ c ∈ cells q) (x d : Point)
    (hx : x ∈ parentCells (lift r p)) (hd : d ∈ dirs) (hy : x.add d ∈ parentCells (lift r q)) : adjacent p q = true := by
  obtain ⟨c,hc,hcx⟩ := (parent_expansion r p hp x).mp hx
  obtain ⟨v,hv,hvx⟩ := (parent_expansion r q hq _).mp hy
  have he := coarse_of_expansion r c x (every_cell_odd _ (goodFrame_of_proper _ hp) _ hc) hcx
  have hf := coarse_of_expansion r v (x.add d) (every_cell_odd _ (goodFrame_of_proper _ hq) _ hv) hvx
  have hnear := coarse_neighbour r x d hd
  rw [he,hf] at hnear
  rcases hnear with eq|eq
  · exact False.elim (h ⟨c,hc,eq ▸ hv⟩)
  · exact adjacent_of_panel p q hp h c d hc hd (eq ▸ hv)

theorem lift_child_proper (r : Point) (p a : Pose) (hp : proper p.g = true) (ha : a ∈ children) :
    proper (compose (lift r p) a).g = true := compose_child_proper _ a hp ha

theorem inflated_pair_legal (r : Point) (p q a b : Pose) (hp : proper p.g = true) (hq : proper q.g = true)
    (ha : a ∈ children) (hb : b ∈ children) (hl : legal pstar p q = true) :
    legal pstar (compose (lift r p) a) (compose (lift r q) b) = true := by
  by_cases he : p = q
  · subst q
    rw [legal_covariance pstar (lift r p) a b hp (List.all_eq_true.mp proper_children a ha) (lift_child_proper r p a hp ha)]
    exact sibling_rule a b ha hb
  · obtain hn|hn := (legal_iff pstar p q).mp hl
    · contradiction
    obtain ⟨hdis,hor⟩ := hn
    by_cases hadj : adjacent p q = true
    · have hr : relative p q ∈ pstar := by
        rcases hor with hbad|hgood
        · exact False.elim (hbad ((adjacent_iff p q).mp hadj))
        · exact hgood
      have hadm := (F129_exact_C1 (doubling (relative p q))).mpr (List.mem_map.mpr ⟨_,hr,rfl⟩)
      have hcross := hadm.2.2 a ha b hb
      rw [← lift_relative r p q hp] at hcross
      have heq : compose (lift r p) (compose (relative (lift r p) (lift r q)) b) = compose (lift r q) b := by
        rw [← pose_assoc (lift r p) _ _ (goodFrame_of_proper _ hp),relative_reconstruct _ _ (show proper (lift r p).g = true from hp)]
      rw [← legal_covariance pstar (lift r p) a _ hp (List.all_eq_true.mp proper_children a ha) (lift_child_proper r p a hp ha),heq] at hcross
      exact hcross
    · have hpd := parent_disjoint_of_coarse r p q hp hq hdis
      apply (legal_iff pstar _ _).mpr
      refine Or.inr ⟨?_,Or.inl ?_⟩
      · rintro ⟨x,hx,hy⟩
        exact hpd ⟨x,(parent_cover (lift r p) (goodFrame_of_proper _ hp) _).mpr ⟨a,ha,hx⟩,
          (parent_cover (lift r q) (goodFrame_of_proper _ hq) _).mpr ⟨b,hb,hy⟩⟩
      · intro hpanel
        have had := (adjacent_iff _ _).mpr hpanel
        obtain ⟨x,hx,d,hd,hy⟩ := adjacent_has_panel _ _ (lift_child_proper r p a hp ha) had
        apply hadj (coarse_panel_of_fine r p q hp hq hdis x d
          ((parent_cover (lift r p) (goodFrame_of_proper _ hp) _).mpr ⟨a,ha,hx⟩) hd
          ((parent_cover (lift r q) (goodFrame_of_proper _ hq) _).mpr ⟨b,hb,hy⟩))

structure PatchLegal (T : Tiling) : Prop where
  orientation : ∀ p, T p → proper p.g = true
  pairwise : ∀ p q, T p → T q → legal pstar p q = true

def inflate (T : Tiling) : Tiling := fun x => ∃ p, T p ∧ ∃ a, a ∈ children ∧ x = compose (lift zero p) a

theorem inflate_mono {T S : Tiling} (h : ∀ p, T p → S p) : ∀ p, inflate T p → inflate S p := by
  intro x hx
  obtain ⟨p,hp,a,ha,he⟩ := hx
  exact ⟨p,h p hp,a,ha,he⟩

theorem inflate_legal {T : Tiling} (h : PatchLegal T) : PatchLegal (inflate T) := by
  constructor
  · intro x hx
    obtain ⟨p,hp,a,ha,rfl⟩ := hx
    exact lift_child_proper _ _ _ (h.orientation p hp) ha
  · intro x y hx hy
    obtain ⟨p,hp,a,ha,rfl⟩ := hx
    obtain ⟨q,hq,b,hb,rfl⟩ := hy
    exact inflated_pair_legal zero p q a b (h.orientation _ hp) (h.orientation _ hq) ha hb (h.pairwise p q hp hq)

def Covered (T : Tiling) (c : Point) : Prop := ∃ p, T p ∧ c ∈ cells p

theorem inflate_covers {T : Tiling} (h : PatchLegal T) (c x : Point) (hc : Covered T c) (hx : x ∈ expand zero c) : Covered (inflate T) x := by
  obtain ⟨p,hp,hcp⟩ := hc
  have he := (parent_expansion zero p (h.orientation _ hp) x).mpr ⟨c,hcp,hx⟩
  obtain ⟨a,ha,hxa⟩ := (parent_cover (lift zero p) (goodFrame_of_proper _ (h.orientation p hp)) x).mp he
  exact ⟨_,⟨p,hp,a,ha,rfl⟩,hxa⟩

def translate (t : Point) (T : Tiling) : Tiling := fun x => ∃ p, T p ∧ x = shift t p

theorem translate_mono (t : Point) {T S : Tiling} (h : ∀ p, T p → S p) : ∀ p, translate t T p → translate t S p := by
  intro x hx
  obtain ⟨p,hp,he⟩ := hx
  exact ⟨p,h p hp,he⟩

theorem shift_as_compose (t : Point) (p : Pose) : shift t p = compose ⟨identity,t⟩ p := by
  simp only [shift,compose,act_identity,Pose.mk.injEq,true_and]
  exact add_comm_point _ _

theorem translate_legal (t : Point) {T : Tiling} (h : PatchLegal T) : PatchLegal (translate t T) := by
  constructor
  · intro x hx
    obtain ⟨p,hp,rfl⟩ := hx
    exact h.orientation p hp
  · intro x y hx hy
    obtain ⟨p,hp,rfl⟩ := hx
    obtain ⟨q,hq,rfl⟩ := hy
    rw [shift_as_compose,shift_as_compose,legal_covariance pstar ⟨identity,t⟩ p q (show proper identity = true by decide)
      (h.orientation p hp) (compose_proper ⟨identity,t⟩ p (show proper identity = true by decide) (h.orientation p hp))]
    exact h.pairwise p q hp hq

theorem translate_covers (t : Point) {T : Tiling} (c : Point) (hc : Covered T c) : Covered (translate t T) (c.add (t.scale 2)) := by
  obtain ⟨p,hp,hcp⟩ := hc
  refine ⟨shift t p,⟨p,hp,rfl⟩,?_⟩
  obtain ⟨x,hx,he⟩ := List.mem_map.mp hcp
  refine List.mem_map.mpr ⟨x,hx,?_⟩
  change transform p x = c at he
  change transform (shift t p) x = c.add (t.scale 2)
  rw [← he]
  simp only [transform,shift,scale_two_add,add_assoc_point]

#print axioms coarse_neighbour
#print axioms inflated_pair_legal
#print axioms inflate_legal
#print axioms inflate_covers
#print axioms translate_legal
#print axioms translate_covers
end F129.Geometry
