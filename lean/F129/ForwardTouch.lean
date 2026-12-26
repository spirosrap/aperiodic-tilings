import ParentSeed
import ForwardPilot
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry

structure ForwardTouchCert where
  p : Pose
  a : Pose
  b : Pose
  x : Point
  d : Point

def ForwardTouchCert.check (c : ForwardTouchCert) : Bool :=
  children.contains c.a && children.contains c.b &&
  (cells c.a).contains c.x && dirs.contains c.d &&
  (cells (compose (doubling c.p) c.b)).contains (c.x.add c.d)

theorem ForwardTouchCert.sound (c : ForwardTouchCert) (hc : c.check = true)
    (hp : proper c.p.g = true) :
    ∃ x, x ∈ doubledBody ∧ ∃ d, d ∈ dirs ∧ x.add d ∈ parentCells (doubling c.p) := by
  simp only [ForwardTouchCert.check,Bool.and_eq_true,List.contains_iff_mem] at hc
  obtain ⟨⟨⟨⟨ha,hb⟩,hx⟩,hd⟩,hy⟩ := hc
  exact ⟨c.x,(concrete_coverage c.x).mp (List.mem_flatMap.mpr ⟨c.a,ha,hx⟩),
    c.d,hd,(parent_cover (doubling c.p) (goodFrame_of_proper c.p.g hp) _).mpr ⟨c.b,hb,hy⟩⟩

theorem forward_check_legal (p a b : Pose) (hc : forwardCheck p = true)
    (ha : a ∈ children) (hb : b ∈ children) :
    (a != compose (doubling p) b) = true ∧ legal pstar a (compose (doubling p) b) = true := by
  have hm : (a,compose (doubling p) b) ∈ crossChildren p :=
    List.mem_flatMap.mpr ⟨a,ha,List.mem_map.mpr ⟨b,hb,rfl⟩⟩
  have h := List.all_eq_true.mp hc _ hm
  simpa only [Bool.and_eq_true] using h

theorem forward_check_disjoint (p : Pose) (hp : proper p.g = true)
    (hc : forwardCheck p = true) :
    ¬ ∃ x, x ∈ doubledBody ∧ x ∈ parentCells (doubling p) := by
  rintro ⟨x,hx,hy⟩
  obtain ⟨a,ha,hxa⟩ := List.mem_flatMap.mp ((concrete_coverage x).mpr hx)
  obtain ⟨b,hb,hxb⟩ := (parent_cover (doubling p) (goodFrame_of_proper p.g hp) x).mp hy
  obtain ⟨hn,hl⟩ := forward_check_legal p a b hc ha hb
  rcases (legal_iff pstar a (compose (doubling p) b)).mp hl with heq|⟨hbad,_⟩
  · simp [heq] at hn
  · exact hbad ⟨x,hxa,hxb⟩

/-- Forward direction for an actual checked touching witness. -/
theorem forward_admitted_of_touch (p : Pose) (hp : proper p.g = true)
    (hc : forwardCheck p = true)
    (ht : ∃ x, x ∈ doubledBody ∧ ∃ d, d ∈ dirs ∧ x.add d ∈ parentCells (doubling p)) :
    ParentAdmitted (doubling p) := by
  exact ⟨hp,⟨forward_check_disjoint p hp hc,ht⟩,
    fun a ha b hb => (forward_check_legal p a b hc ha hb).2⟩

#print axioms ForwardTouchCert.sound
#print axioms forward_check_disjoint
#print axioms forward_admitted_of_touch
end F129.Geometry
