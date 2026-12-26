import Quotient
set_option warningAsError true
set_option maxRecDepth 8192
namespace F129.Geometry

def shift (t : Point) (p : Pose) : Pose := ⟨p.g,p.t.add t⟩
def Period (T : Tiling) (t : Point) : Prop := ∀ p, T p ↔ T (shift t p)

theorem shift_child (t : Point) (p a : Pose) : shift t (compose p a) = compose (shift t p) a := by
  simp only [shift,compose,Pose.mk.injEq,true_and]
  rw [add_assoc_point,add_comm_point (act p.g a.t) t,← add_assoc_point]

theorem period_children {T : Tiling} {t : Point} (h : Period T t) (p : Pose) :
    allChildren T p ↔ allChildren T (shift t p) := by
  constructor
  · intro hp a ha
    rw [← shift_child]
    exact (h _).mp (hp a ha)
  · intro hp a ha
    apply (h _).mpr
    rw [shift_child]
    exact hp a ha

theorem lift_shift (r t : Point) (p : Pose) : shift (t.scale 2) (lift r p) = lift r (shift t p) := by
  simp only [shift,lift,Pose.mk.injEq,true_and]
  rw [scale_two_add,add_assoc_point]

theorem shift_even (p t : Point) (he : (p.add t).residue = p.residue) : ∃ w : Point, t = w.scale 2 := by
  cases p; cases t
  simp only [Point.residue,Point.add,Point.mk.injEq] at he
  rename_i px py pz pw tx ty tz tw
  refine ⟨⟨tx/2,ty/2,tz/2,tw/2⟩,?_⟩
  simp only [Point.scale,Point.mk.injEq]
  omega

theorem period_halves {T : Tiling} (h : RegisteredLegal T) {t : Point} (per : Period T t) :
    ∃ w, t = w.scale 2 ∧ Period (quotient h) w := by
  let c : Cell := gridCell zero
  obtain ⟨p,hp,_⟩ := quotient_covers h c
  let P := quotientParent h p hp
  let Q : RegisteredParent := ⟨shift t P.val,P.property⟩
  have hP := quotientParent_complete h p hp
  have hQ : CompleteParent T Q := (complete_iff_allChildren T Q).mpr
    ((period_children per P.val).mp ((complete_iff_allChildren T P).mp hP))
  have h1 := completePar_phase h P hP
  have h2 := completePar_phase h Q hQ
  have he := h2.trans h1.symm
  change (P.val.t.add t).residue = P.val.t.residue at he
  obtain ⟨w,hw⟩ := shift_even P.val.t t he
  refine ⟨w,hw,?_⟩
  intro q
  change (proper q.g = true ∧ allChildren T (lift (commonResidue h) q)) ↔
    (proper q.g = true ∧ allChildren T (lift (commonResidue h) (shift w q)))
  rw [← lift_shift,← hw]
  exact and_congr_right (fun _ => period_children per _)

abbrev LegalState := { T : Tiling // RegisteredLegal T }
def coord (p : Point) (i : Fin 4) : Int := p.component (i.val+1)
def point (v : F129.Vec) : Point := ⟨v 0,v 1,v 2,v 3⟩
theorem coord_point (v : F129.Vec) : coord (point v) = v := by
  funext i
  match i with
  | ⟨0,_⟩ | ⟨1,_⟩ | ⟨2,_⟩ | ⟨3,_⟩ => rfl
  | ⟨n+4,h⟩ => omega

theorem point_coord (p : Point) : point (coord p) = p := by cases p; rfl

theorem point_scale (p : Point) (i : Fin 4) : coord (p.scale 2) i = 2*coord p i := by
  match i with
  | ⟨0,_⟩ | ⟨1,_⟩ | ⟨2,_⟩ | ⟨3,_⟩ => rfl
  | ⟨n+4,h⟩ => omega

theorem F129_no_nonzero_period {T : Tiling} (h : RegisteredLegal T) (t : Point) (hp : Period T t) : t = zero := by
  let per : LegalState → F129.Vec → Prop := fun s v => Period s.val (point v)
  have halve : ∀ s v, per s v → ∃ s' w, per s' w ∧ ∀ i, v i = 2*w i := by
    intro s v hv
    obtain ⟨w,he,hw⟩ := period_halves s.property hv
    refine ⟨⟨quotient s.property,quotient_legal s.property⟩,coord w,?_ ,?_⟩
    · change Period (quotient s.property) (point (coord w))
      rwa [point_coord]
    · intro i
      have eq := congrFun (congrArg coord he) i
      rw [coord_point,point_scale] at eq
      exact eq
  have hper : per ⟨T,h⟩ (coord t) := by
    change Period T (point (coord t)); rwa [point_coord]
  have he := F129.no_nonzero_period_of_halving per halve hper
  have eq := congrArg point he
  rw [point_coord] at eq
  exact eq

#print axioms period_halves
#print axioms F129_no_nonzero_period
end F129.Geometry
