import ParentSeed
set_option warningAsError true
namespace F129.Geometry

def GoodParent (q : Pose) : Prop := q ∈ pstar.map doubling

inductive ReverseCert where
  | accepted (q : Pose)
  | overlapped (q a b : Pose) (x : Point)
  | forbidden (q a b : Pose) (y : Point)
  deriving Repr

def ReverseCert.pose : ReverseCert → Pose
  | .accepted q | .overlapped q _ _ _ | .forbidden q _ _ _ => q

def ReverseCert.check : ReverseCert → Bool
  | .accepted q => (pstar.map doubling).contains q
  | .overlapped q a b x =>
      children.contains a && children.contains b &&
      (cells a).contains x && (cells (compose q b)).contains x
  | .forbidden q a b y =>
      children.contains a && children.contains b &&
      a != compose q b && (exterior a).contains y &&
      (cells (compose q b)).contains y &&
      !pstar.contains (relative a (compose q b))

theorem ReverseCert.sound (c : ReverseCert) (hc : c.check = true) :
    ParentAdmitted c.pose → GoodParent c.pose := by
  cases c with
  | accepted q =>
    intro _
    exact List.contains_iff_mem.mp hc
  | overlapped q a b x =>
    intro h
    simp only [ReverseCert.check, Bool.and_eq_true, List.contains_iff_mem] at hc
    obtain ⟨⟨⟨ha,hb⟩,hxa⟩,hxb⟩ := hc
    have hroot := (concrete_coverage x).mp (List.mem_flatMap.mpr ⟨a,ha,hxa⟩)
    have hright := (parent_cover q (goodFrame_of_proper q.g h.1) x).mpr ⟨b,hb,hxb⟩
    exact False.elim (h.2.1.1 ⟨x,hroot,hright⟩)
  | forbidden q a b y =>
    intro h
    simp only [ReverseCert.check, Bool.and_eq_true, List.contains_iff_mem] at hc
    obtain ⟨⟨⟨⟨⟨ha,hb⟩,hd⟩,he⟩,hy⟩,hr⟩ := hc
    have hneq : a ≠ compose q b := by
      intro eq
      simp [eq] at hd
    have hrel : relative a (compose q b) ∉ pstar := by
      intro hmem
      have ht := List.contains_iff_mem.mpr hmem
      rw [ht] at hr
      simp at hr
    rcases (legal_iff pstar a (compose q b)).mp (h.2.2 a ha b hb) with heq | ⟨_,hn|hl⟩
    · exact False.elim (hneq heq)
    · exact False.elim (hn ⟨y,he,hy⟩)
    · exact False.elim (hrel hl)

theorem reverse_of_certificate_cover (cs : List ReverseCert)
    (checks : cs.all ReverseCert.check = true)
    (coverage : ∀ q, q ∈ reverseUniverse → ∃ c, c ∈ cs ∧ c.pose = q)
    (q : Pose) (admitted : ParentAdmitted q) :
    GoodParent q := by
  obtain ⟨c,hc,he⟩ := coverage q (reverse_candidate_complete q admitted)
  have hv := List.all_eq_true.mp checks c hc
  exact he ▸ c.sound hv (he.symm ▸ admitted)

#print axioms ReverseCert.sound
#print axioms reverse_of_certificate_cover
end F129.Geometry
