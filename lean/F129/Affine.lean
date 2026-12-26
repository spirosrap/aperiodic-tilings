import Concrete
import ReverseReduction
set_option warningAsError true
namespace F129.Geometry

def GoodRow (a : Int) : Prop :=
  a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 ∨ a = -1 ∨ a = -2 ∨ a = -3 ∨ a = -4

def GoodFrame (g : Frame) : Prop :=
  GoodRow g.x ∧ GoodRow g.y ∧ GoodRow g.z ∧ GoodRow g.w

theorem add_assoc_point (a b c : Point) :
    (a.add b).add c = a.add (b.add c) := by
  cases a; cases b; cases c
  simp only [Point.add, Point.mk.injEq]
  omega

theorem add_zero_point (a : Point) : a.add zero = a := by
  cases a
  simp [Point.add, zero]

theorem zero_add_point (a : Point) : zero.add a = a := by
  cases a
  simp [Point.add, zero]

theorem component_add (p q : Point) (i : Nat) :
    (p.add q).component i = p.component i + q.component i := by
  match i with
  | 0 | 1 | 2 | 3 | 4 | _+5 => rfl

theorem component_zero (i : Nat) : zero.component i = 0 := by
  match i with
  | 0 | 1 | 2 | 3 | 4 | _+5 => rfl

theorem signed_add (p q : Point) (i : Int) :
    signedComponent (p.add q) i = signedComponent p i + signedComponent q i := by
  unfold signedComponent
  rw [component_add]
  split <;> omega

theorem signed_zero (i : Int) : signedComponent zero i = 0 := by
  simp [signedComponent, component_zero]

theorem signed_flip (p : Point) (i : Int) :
    signedComponent p (-i) = -signedComponent p i := by
  by_cases h : i < 0
  · have hn : ¬ 0 < i := by omega
    simp [signedComponent, h, hn]
  · by_cases hp : 0 < i
    · have hn : ¬ i ≤ 0 := by omega
      simp [signedComponent, h, hn]
    · have hz : i = 0 := by omega
      simp [hz, signedComponent, Point.component]

theorem act_add (g p q : Point) : act g (p.add q) = (act g p).add (act g q) := by
  change Point.mk (signedComponent (p.add q) g.x) (signedComponent (p.add q) g.y)
    (signedComponent (p.add q) g.z) (signedComponent (p.add q) g.w) =
    Point.mk (signedComponent p g.x + signedComponent q g.x)
      (signedComponent p g.y + signedComponent q g.y)
      (signedComponent p g.z + signedComponent q g.z)
      (signedComponent p g.w + signedComponent q g.w)
  rw [signed_add, signed_add, signed_add, signed_add]

theorem act_zero (g : Point) : act g zero = zero := by
  simp only [act, signed_zero]
  rfl

theorem act_identity (p : Point) : act identity p = p := by
  cases p
  rfl

theorem act_on_identity_row (i : Int) (hi : GoodRow i) : signedComponent identity i = i := by
  rcases hi with h|h|h|h|h|h|h|h <;> subst i <;> rfl

theorem act_on_identity (g : Frame) (hg : GoodFrame g) : act g identity = g := by
  rcases g with ⟨a,b,c,d⟩
  rcases hg with ⟨ha,hb,hc,hd⟩
  simp only [act, act_on_identity_row a ha, act_on_identity_row b hb,
    act_on_identity_row c hc, act_on_identity_row d hd]

theorem signed_act (h p : Point) (a : Int) (ha : GoodRow a) :
    signedComponent (act h p) a = signedComponent p (signedComponent h a) := by
  rcases ha with h1|h1|h1|h1|h1|h1|h1|h1 <;> subst a
  · rfl
  · rfl
  · rfl
  · rfl
  · change -signedComponent p h.x = signedComponent p (-h.x)
    exact (signed_flip p h.x).symm
  · change -signedComponent p h.y = signedComponent p (-h.y)
    exact (signed_flip p h.y).symm
  · change -signedComponent p h.z = signedComponent p (-h.z)
    exact (signed_flip p h.z).symm
  · change -signedComponent p h.w = signedComponent p (-h.w)
    exact (signed_flip p h.w).symm

theorem act_assoc (g h p : Point) (hg : GoodFrame g) :
    act g (act h p) = act (act g h) p := by
  rcases g with ⟨a,b,c,d⟩
  rcases hg with ⟨ha,hb,hc,hd⟩
  change Point.mk (signedComponent (act h p) a) (signedComponent (act h p) b)
    (signedComponent (act h p) c) (signedComponent (act h p) d) =
    Point.mk (signedComponent p (signedComponent h a)) (signedComponent p (signedComponent h b))
      (signedComponent p (signedComponent h c)) (signedComponent p (signedComponent h d))
  rw [signed_act h p a ha, signed_act h p b hb, signed_act h p c hc, signed_act h p d hd]

theorem goodRow_of_abs (a : Int) (h : 1 ≤ a.natAbs ∧ a.natAbs ≤ 4) : GoodRow a := by
  unfold GoodRow
  omega

theorem goodFrame_of_proper (g : Frame) (hp : proper g = true) : GoodFrame g := by
  simp only [proper, Bool.and_eq_true] at hp
  have hall : (g.list.map Int.natAbs).all (fun a => a ≥ 1 && a ≤ 4) = true := by
    grind
  have each := List.all_eq_true.mp hall
  have hrow : ∀ a : Int, a ∈ g.list → GoodRow a := by
    intro a ha
    apply goodRow_of_abs
    have h := each a.natAbs (List.mem_map.mpr ⟨a,ha,rfl⟩)
    simpa using h
  exact ⟨hrow g.x (by simp [Point.list]), hrow g.y (by simp [Point.list]),
    hrow g.z (by simp [Point.list]), hrow g.w (by simp [Point.list])⟩

theorem pose_left_identity (p : Pose) : compose root p = p := by
  cases p
  simp [compose,root,act_identity,zero_add_point]

theorem pose_right_identity (p : Pose) (hp : GoodFrame p.g) :
    compose p root = p := by
  cases p
  simp [compose,root,act_on_identity _ hp,act_zero,add_zero_point]

theorem pose_assoc (a b c : Pose) (ha : GoodFrame a.g) :
    compose (compose a b) c = compose a (compose b c) := by
  simp only [compose]
  rw [← act_assoc a.g b.g c.g ha, ← act_assoc a.g b.g c.t ha, act_add, add_assoc_point]

theorem child_right_inverses : children.all (fun a => compose a (inverse a) == root) = true := by
  decide +kernel

theorem child_valid (a : Pose) (ha : a ∈ children) : GoodFrame a.g :=
  goodFrame_of_proper a.g (List.all_eq_true.mp proper_children a ha)

theorem child_inverse (a : Pose) (ha : a ∈ children) : compose a (inverse a) = root :=
  beq_iff_eq.mp (List.all_eq_true.mp child_right_inverses a ha)

theorem reconstruct_concrete (a b q r : Pose)
    (ha : a ∈ children) (hb : b ∈ children) (hq : proper q.g = true)
    (hr : r = relative a (compose q b)) :
    q = compose (compose a r) (inverse b) := by
  have h : compose a r = compose q b := by
    rw [hr, relative, ← pose_assoc a (inverse a) (compose q b) (child_valid a ha),
      child_inverse a ha, pose_left_identity]
  rw [h, pose_assoc q b (inverse b) (goodFrame_of_proper q.g hq),
    child_inverse b hb, pose_right_identity q (goodFrame_of_proper q.g hq)]

def reverseUniverse : List Pose := F129.Reverse.candidates compose inverse children pstar

theorem concrete_candidate_contains {q a b r : Pose}
    (ha : a ∈ children) (hb : b ∈ children) (hr : r ∈ pstar)
    (hq : proper q.g = true) (he : r = relative a (compose q b)) :
    q ∈ reverseUniverse := by
  have eq := reconstruct_concrete a b q r ha hb hq he
  exact List.mem_flatMap.mpr ⟨a,ha,List.mem_flatMap.mpr ⟨b,hb,
    List.mem_map.mpr ⟨r,hr,eq.symm⟩⟩⟩

#print axioms act_assoc
#print axioms goodFrame_of_proper
#print axioms pose_assoc
#print axioms child_inverse
#print axioms reconstruct_concrete
#print axioms concrete_candidate_contains
end F129.Geometry
