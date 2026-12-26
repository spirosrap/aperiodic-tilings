import Affine
import Reflection
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry

def transform (p : Pose) (x : Point) : Point := (act p.g x).add (p.t.scale 2)

theorem add_comm_point (a b : Point) : a.add b = b.add a := by
  cases a; cases b
  simp only [Point.add, Point.mk.injEq]
  omega

theorem scale_two_add (a b : Point) : (a.add b).scale 2 = (a.scale 2).add (b.scale 2) := by
  cases a; cases b
  simp only [Point.add, Point.scale, Point.mk.injEq]
  omega

theorem component_two (p : Point) (i : Nat) :
    (p.scale 2).component i = 2 * p.component i := by
  match i with
  | 0 | 1 | 2 | 3 | 4 | _+5 => rfl

theorem signed_two (p : Point) (i : Int) :
    signedComponent (p.scale 2) i = 2*signedComponent p i := by
  unfold signedComponent
  rw [component_two]
  split <;> omega

theorem act_two (g p : Point) : act g (p.scale 2) = (act g p).scale 2 := by
  change Point.mk (signedComponent (p.scale 2) g.x) (signedComponent (p.scale 2) g.y)
    (signedComponent (p.scale 2) g.z) (signedComponent (p.scale 2) g.w) =
    Point.mk (2*signedComponent p g.x) (2*signedComponent p g.y)
      (2*signedComponent p g.z) (2*signedComponent p g.w)
  rw [signed_two,signed_two,signed_two,signed_two]

theorem transform_compose (p a : Pose) (x : Point) (hp : GoodFrame p.g) :
    transform (compose p a) x = transform p (transform a x) := by
  simp only [transform, compose]
  rw [← act_assoc p.g a.g x hp, scale_two_add, act_add, act_two]
  simp only [add_assoc_point]
  rw [add_comm_point (p.t.scale 2) ((act p.g a.t).scale 2)]

theorem child_transport (p a : Pose) (hp : GoodFrame p.g) :
    cells (compose p a) = (cells a).map (transform p) := by
  change body.map (transform (compose p a)) = (body.map (transform a)).map (transform p)
  rw [List.map_map]
  have eq : transform (compose p a) = (transform p) ∘ (transform a) := by
    funext x
    exact transform_compose p a x hp
  rw [eq]

def parentCells (p : Pose) : List Point := doubledBody.map (transform p)

theorem parent_cover (p : Pose) (hp : GoodFrame p.g) (x : Point) :
    x ∈ parentCells p ↔ ∃ a, a ∈ children ∧ x ∈ cells (compose p a) := by
  constructor
  · intro hx
    obtain ⟨y, hy, he⟩ := List.mem_map.mp hx
    obtain ⟨a, ha, hya⟩ := List.mem_flatMap.mp ((concrete_coverage y).mpr hy)
    refine ⟨a,ha,?_⟩
    rw [child_transport p a hp]
    exact List.mem_map.mpr ⟨y,hya,he⟩
  · rintro ⟨a,ha,hx⟩
    rw [child_transport p a hp] at hx
    obtain ⟨y,hy,he⟩ := List.mem_map.mp hx
    exact List.mem_map.mpr ⟨y,(concrete_coverage y).mp (List.mem_flatMap.mpr ⟨a,ha,hy⟩),he⟩

/-- Check exact exterior coverage for the sixteen left children without
    assuming rotation-equivariance of the exterior implementation. -/
def computedExterior (a : Pose) : List Point :=
  ((cells a).flatMap fun x => dirs.map x.add).filter (! (cells a).contains ·)

theorem left_child_exterior : children.all (fun a =>
    (computedExterior a).all (exterior a).contains) = true := by decide +kernel

theorem adjacent_cell_exterior
    (a : Pose) (ha : a ∈ children) (x d : Point)
    (hx : x ∈ cells a) (hd : d ∈ dirs) (hn : x.add d ∉ cells a) :
    x.add d ∈ exterior a := by
  have h0 : x.add d ∈ (cells a).flatMap (fun c => dirs.map c.add) :=
    List.mem_flatMap.mpr ⟨x,hx,List.mem_map.mpr ⟨d,hd,rfl⟩⟩
  have h1 : x.add d ∈ computedExterior a := by
    apply List.mem_filter.mpr
    refine ⟨h0,?_⟩
    cases h : (cells a).contains (x.add d) with
    | false => rfl
    | true => exact False.elim (hn (List.contains_iff_mem.mp h))
  have hall := List.all_eq_true.mp left_child_exterior a ha
  exact List.contains_iff_mem.mp (List.all_eq_true.mp hall (x.add d) h1)

/-- Parent q touches the root's doubled chair along at least one unit panel. -/
def ParentTouch (q : Pose) : Prop :=
  (¬ ∃ x, x ∈ doubledBody ∧ x ∈ parentCells q) ∧
  ∃ x, x ∈ doubledBody ∧ ∃ d, d ∈ dirs ∧ x.add d ∈ parentCells q

def ParentAdmitted (q : Pose) : Prop :=
  proper q.g = true ∧ ParentTouch q ∧
  ∀ a, a ∈ children → ∀ b, b ∈ children → legal pstar a (compose q b) = true

/-- Completeness of the reduced reverse universe for genuine registered
    parent contacts, from exact dissection, affine equations and a shared
    unit panel. No finite witness result is used by this implication. -/
theorem admitted_has_seed (q : Pose) (h : ParentAdmitted q) :
    ∃ a, a ∈ children ∧ ∃ b, b ∈ children ∧
      ∃ r, r ∈ pstar ∧ r = relative a (compose q b) := by
  obtain ⟨hq,ht,hlegal⟩ := h
  obtain ⟨hdis,x,hx,d,hd,hy⟩ := ht
  obtain ⟨a,ha,hxa⟩ := List.mem_flatMap.mp ((concrete_coverage x).mpr hx)
  obtain ⟨b,hb,hyb⟩ := (parent_cover q (goodFrame_of_proper q.g hq) (x.add d)).mp hy
  have hnot : x.add d ∉ cells a := by
    intro hc
    exact hdis ⟨x.add d,(concrete_coverage _).mp (List.mem_flatMap.mpr ⟨a,ha,hc⟩),hy⟩
  have houter := adjacent_cell_exterior a ha x d hxa hd hnot
  have htouch : ∃ c, c ∈ exterior a ∧ c ∈ cells (compose q b) :=
    ⟨x.add d,houter,hyb⟩
  rcases (legal_iff pstar a (compose q b)).mp (hlegal a ha b hb) with heq | ⟨_,hn|hr⟩
  · exact False.elim (hnot (heq ▸ hyb))
  · exact False.elim (hn htouch)
  · exact ⟨a,ha,b,hb,relative a (compose q b),hr,rfl⟩

theorem reverse_candidate_complete (q : Pose) (h : ParentAdmitted q) :
    q ∈ reverseUniverse := by
  obtain ⟨a,ha,b,hb,r,hr,he⟩ := admitted_has_seed q h
  exact concrete_candidate_contains ha hb hr h.1 he

#print axioms transform_compose
#print axioms parent_cover
#print axioms adjacent_cell_exterior
#print axioms admitted_has_seed
#print axioms reverse_candidate_complete
end F129.Geometry
