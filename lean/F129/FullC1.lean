import ForwardAll
import ForwardTouchData
import ReverseAll
set_option warningAsError true
namespace F129.Geometry
/-- Exact C1 equality for the specified marked registered F129 contact
    model: a genuine proper parent pose admitted by all cross-child
    contacts is precisely the doubled image of a listed unit contact. -/
theorem F129_exact_C1 (q : Pose) :
    ParentAdmitted q ↔ q ∈ pstar.map doubling := by
  constructor
  · exact reverse_C1 q
  · intro h
    obtain ⟨p,hp,he⟩ := List.mem_map.mp h
    rw [← he]
    exact forward_admitted_of_touch p (List.all_eq_true.mp contact_frames p hp)
      (forward_all p hp) (forward_touch_of_mem p hp)

#print axioms F129_exact_C1
end F129.Geometry
