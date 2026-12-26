import Model
import ParentSeed
set_option warningAsError true
namespace F129.Geometry

/-- Parent placements must themselves be proper signed frames. Restrict
    the parent type rather than silently requiring socket transport for
    malformed frames that are not geometric poses. -/
abbrev RegisteredParent := { p : Pose // proper p.g = true }

def registeredRules (T : Tiling) : F129.LocalRules Pose RegisteredParent Cell where
  present := T
  child := fun p x => x ∈ children.map (compose p.val)
  center := fun p => compose p.val centre
  owns := fun p c => c.val ∈ cells p
  exposed := fun p c => c.val ∈ exterior p
  observed := fun x y => T y ∧ (y = x ∨ adjacent x y = true)
  fits := fun a b => legal pstar a b = true

theorem exterior_transport (p a : Pose) (hp : GoodFrame p.g) :
    exterior (compose p a) = (exterior a).map (transform p) := by
  change skin.map (transform (compose p a)) = (skin.map (transform a)).map (transform p)
  rw [List.map_map]
  have eq : transform (compose p a) = (transform p) ∘ (transform a) := by
    funext x
    exact transform_compose p a x hp
  rw [eq]

theorem signed_odd (x : Point) (i : Int) (hx : OddPoint x) (hi : GoodRow i) :
    signedComponent x i % 2 = 1 := by
  rcases hx with ⟨hx,hy,hz,hw⟩
  rcases hi with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact hx
  · exact hy
  · exact hz
  · exact hw
  · change (-x.x) % 2 = 1
    omega
  · change (-x.y) % 2 = 1
    omega
  · change (-x.z) % 2 = 1
    omega
  · change (-x.w) % 2 = 1
    omega

theorem transformed_odd (p : Pose) (x : Point) (hp : GoodFrame p.g) (hx : OddPoint x) :
    OddPoint (transform p x) := by
  rcases hp with ⟨ha,hb,hc,hd⟩
  have a := signed_odd x p.g.x hx ha
  have b := signed_odd x p.g.y hx hb
  have c := signed_odd x p.g.z hx hc
  have d := signed_odd x p.g.w hx hd
  simp only [OddPoint, transform, Point.add, act, Point.scale]
  omega

instance (c : Point) : Decidable (OddPoint c) := by
  unfold OddPoint
  infer_instance

theorem base_cells_odd : body.all (fun c => decide (OddPoint c)) = true := by decide

theorem every_cell_odd (p : Pose) (hp : GoodFrame p.g) (x : Point) (hx : x ∈ cells p) :
    OddPoint x := by
  obtain ⟨y,hy,he⟩ := List.mem_map.mp hx
  have ho : OddPoint y := of_decide_eq_true (List.all_eq_true.mp base_cells_odd y hy)
  have h := transformed_odd p y hp ho
  exact he ▸ h

theorem centre_good : GoodFrame centre.g := by
  exact ⟨Or.inl rfl, Or.inr (Or.inl rfl), Or.inr (Or.inr (Or.inl rfl)),
    Or.inr (Or.inr (Or.inr (Or.inl rfl)))⟩

theorem concrete_center_socket (T : Tiling) (p : RegisteredParent) (x : Pose)
    (hx : (registeredRules T).child p x) (hneq : x ≠ (registeredRules T).center p) :
    ∃ c : Cell, (registeredRules T).exposed x c ∧
      (registeredRules T).owns ((registeredRules T).center p) c := by
  obtain ⟨a,ha,he⟩ := List.mem_map.mp hx
  have hne : a ≠ centre := by
    intro h
    apply hneq
    exact he.symm.trans (congrArg (compose p.val) h)
  have hout : a ∈ children.drop 1 := by
    change a ∈ centre :: (children.drop 1) at ha
    rcases List.mem_cons.mp ha with heq|hm
    · exact False.elim (hne heq)
    · exact hm
  have htouch := List.all_eq_true.mp center_socket a hout
  have hadj : adjacent a centre = true := by
    change touching a centre = true at htouch
    simp only [touching, Bool.and_eq_true] at htouch
    exact htouch.2
  obtain ⟨y,hye,hyc⟩ := (adjacent_iff a centre).mp hadj
  have hyodd := every_cell_odd centre centre_good y hyc
  have hp := goodFrame_of_proper p.val.g p.property
  let c : Cell := ⟨transform p.val y, transformed_odd p.val y hp hyodd⟩
  refine ⟨c,?_ ,?_⟩
  · change transform p.val y ∈ exterior x
    rw [← he, exterior_transport p.val a hp]
    exact List.mem_map.mpr ⟨y,hye,rfl⟩
  · change transform p.val y ∈ cells (compose p.val centre)
    rw [child_transport p.val centre hp]
    exact List.mem_map.mpr ⟨y,hyc,rfl⟩

/-- Seven of nine local assumptions now come from exact registered geometry;
    U and Pr are the two remaining finite universal assertions here. -/
theorem registered_hypotheses_of_U_Pr {T : Tiling} (h : RegisteredLegal T)
    (U : ∀ x, T x → ∃ p, F129.Compatible (registeredRules T) x p ∧
      ∀ q, F129.Compatible (registeredRules T) x q → q = p)
    (Pr : ∀ x p, T x → F129.Compatible (registeredRules T) x p →
      T ((registeredRules T).center p) → ∀ y, (registeredRules T).child p y →
        y = x ∨ y = (registeredRules T).center p ∨
        (registeredRules T).observed x y ∨ (registeredRules T).observed ((registeredRules T).center p) y) :
    F129.LocalHypotheses (registeredRules T) := by
  constructor
  · exact h.covers
  · intro x y hx hy
    exact hy.1
  · intro x y c hx hy he ho
    exact ⟨hy, Or.inr ((adjacent_iff x y).mpr ⟨c.val,he,ho⟩)⟩
  · exact h.pairwise
  · intro a b c hfit ha hb
    rcases (legal_iff pstar a b).mp hfit with heq | hbad
    · exact heq
    · exact False.elim (hbad.1 ⟨c.val,ha,hb⟩)
  · intro p
    change compose p.val centre ∈ children.map (compose p.val)
    exact List.mem_map.mpr ⟨centre, by simp [children, centre, identity], rfl⟩
  · exact concrete_center_socket T
  · exact U
  · exact Pr

#print axioms exterior_transport
#print axioms transformed_odd
#print axioms concrete_center_socket
#print axioms registered_hypotheses_of_U_Pr
end F129.Geometry
