import BlockGeometry
set_option warningAsError true
set_option maxRecDepth 8192
namespace F129.Geometry

def allChildren (T : Tiling) (p : Pose) : Prop := ∀ a, a ∈ children → T (compose p a)

theorem complete_iff_allChildren (T : Tiling) (p : RegisteredParent) : CompleteParent T p ↔ allChildren T p.val := by
  constructor
  · intro h a ha; exact h _ (List.mem_map.mpr ⟨a,ha,rfl⟩)
  · intro h x hx
    obtain ⟨a,ha,rfl⟩ := List.mem_map.mp hx
    exact h a ha

noncomputable def quotient {T : Tiling} (h : RegisteredLegal T) : Tiling :=
  fun p => proper p.g = true ∧ allChildren T (lift (commonResidue h) p)

noncomputable def quotientParent {T : Tiling} (h : RegisteredLegal T) (p : Pose) (hp : quotient h p) : RegisteredParent :=
  ⟨lift (commonResidue h) p,hp.1⟩

theorem quotientParent_complete {T : Tiling} (h : RegisteredLegal T) (p : Pose) (hp : quotient h p) :
    CompleteParent T (quotientParent h p hp) := (complete_iff_allChildren T _).mpr hp.2

theorem quotient_covers {T : Tiling} (h : RegisteredLegal T) (c : Cell) : ∃ p, quotient h p ∧ c.val ∈ cells p := by
  let x := (c.val.scale 2).add (((commonResidue h).scale 2).add ⟨1,1,1,1⟩)
  have hx : x ∈ expand (commonResidue h) c.val := List.mem_map.mpr ⟨⟨1,1,1,1⟩,by decide,rfl⟩
  let fine : Cell := ⟨x,expand_odd _ _ _ hx⟩
  obtain ⟨p,hp,hcell⟩ := completePar_covers h fine
  obtain ⟨q,hq,he⟩ := completePar_lift h p hp
  have ht := (complete_iff_allChildren T p).mp hp
  rw [he] at ht hcell
  obtain ⟨z,hz,hzx⟩ := (parent_expansion (commonResidue h) q hq x).mp hcell
  have hzodd := every_cell_odd q (goodFrame_of_proper _ hq) z hz
  have ec := coarse_of_expansion _ _ _ c.property hx
  have ez := coarse_of_expansion _ _ _ hzodd hzx
  exact ⟨q,⟨hq,ht⟩,(ez.symm.trans ec) ▸ hz⟩

theorem quotient_disjoint {T : Tiling} (h : RegisteredLegal T) (p q : Pose)
    (hp : quotient h p) (hq : quotient h q) (hne : p ≠ q) : ¬ ∃ c, c ∈ cells p ∧ c ∈ cells q := by
  rintro ⟨c,hc,hcq⟩
  let x := (c.scale 2).add (((commonResidue h).scale 2).add ⟨1,1,1,1⟩)
  have hx : x ∈ expand (commonResidue h) c := List.mem_map.mpr ⟨⟨1,1,1,1⟩,by decide,rfl⟩
  have xp := (parent_expansion _ _ hp.1 _).mpr ⟨c,hc,hx⟩
  have xq := (parent_expansion _ _ hq.1 _).mpr ⟨c,hcq,hx⟩
  have he := completePar_disjoint h _ _ (quotientParent_complete h p hp) (quotientParent_complete h q hq) x xp xq
  exact hne (lift_injective _ _ _ (congrArg Subtype.val he))

theorem doubling_injective (p q : Pose) (h : doubling p = doubling q) : p = q := by
  rcases p with ⟨a,⟨x,y,z,w⟩⟩
  rcases q with ⟨b,⟨u,v,s,t⟩⟩
  simp only [doubling,Point.scale,Pose.mk.injEq,Point.mk.injEq] at h ⊢
  exact ⟨h.1,by omega,by omega,by omega,by omega⟩

theorem quotient_contact {T : Tiling} (h : RegisteredLegal T) (p q : Pose)
    (hp : quotient h p) (hq : quotient h q) (hne : p ≠ q) (hc : adjacent p q = true) : relative p q ∈ pstar := by
  obtain ⟨c,hc,d,hd,hdq⟩ := adjacent_has_panel p q hp.1 hc
  obtain ⟨x,hx,hy⟩ := fine_panel (commonResidue h) c d hd
  have xp := (parent_expansion _ _ hp.1 _).mpr ⟨c,hc,hx⟩
  have yq := (parent_expansion _ _ hq.1 _).mpr ⟨c.add d,hdq,hy⟩
  have hpn : quotientParent h p hp ≠ quotientParent h q hq := by
    intro he
    exact hne (lift_injective _ _ _ (congrArg Subtype.val he))
  have hadm := admitted_of_complete_touch h _ _ (quotientParent_complete h p hp) (quotientParent_complete h q hq) hpn x d xp hd yq
  have hmem := (F129_exact_C1 _).mp hadm
  change relative (lift (commonResidue h) p) (lift (commonResidue h) q) ∈ pstar.map doubling at hmem
  rw [lift_relative _ _ _ hp.1] at hmem
  obtain ⟨r,hr,he⟩ := List.mem_map.mp hmem
  exact doubling_injective _ _ he ▸ hr

theorem quotient_legal {T : Tiling} (h : RegisteredLegal T) : RegisteredLegal (quotient h) := by
  constructor
  · intro p hp; exact hp.1
  · exact quotient_covers h
  · intro p q hp hq
    apply (legal_iff pstar p q).mpr
    by_cases he : p = q
    · exact Or.inl he
    · refine Or.inr ⟨quotient_disjoint h p q hp hq he,?_⟩
      by_cases hc : adjacent p q = true
      · exact Or.inr (quotient_contact h p q hp hq he hc)
      · exact Or.inl (fun hpanel => hc ((adjacent_iff p q).mpr hpanel))

#print axioms quotient_covers
#print axioms quotient_contact
#print axioms quotient_legal
end F129.Geometry
