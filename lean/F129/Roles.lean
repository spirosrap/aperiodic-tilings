import ActualCover
set_option warningAsError true
set_option maxRecDepth 16384
set_option maxHeartbeats 6000000
namespace F129.Geometry

def parentFrom (x a : Pose) : Pose := compose x (inverse a)

theorem candidate_frame_table : properFrames.all (fun g =>
    children.all (fun a => proper (act g (inverseFrame a.g)))) = true := by decide +kernel

theorem child_frame_table : properFrames.all (fun g =>
    children.all (fun a => proper (act g a.g))) = true := by decide +kernel

theorem parentFrom_proper (x a : Pose) (hx : proper x.g = true) (ha : a ∈ children) :
    proper (parentFrom x a).g = true :=
  List.all_eq_true.mp (List.all_eq_true.mp candidate_frame_table x.g (proper_mem_frames x.g hx)) a ha

theorem compose_child_proper (p a : Pose) (hp : proper p.g = true) (ha : a ∈ children) :
    proper (compose p a).g = true :=
  List.all_eq_true.mp (List.all_eq_true.mp child_frame_table p.g (proper_mem_frames p.g hp)) a ha

def parentFor (x a : Pose) (hx : proper x.g = true) (ha : a ∈ children) : RegisteredParent :=
  ⟨parentFrom x a,parentFrom_proper x a hx ha⟩

theorem role_root (x a : Pose) (hx : proper x.g = true) (ha : a ∈ children) :
    compose (parentFrom x a) a = x := by
  rw [parentFrom,pose_assoc x (inverse a) a (goodFrame_of_proper x.g hx),
    left_pose_inverse a (List.all_eq_true.mp proper_children a ha),
    pose_right_identity x (goodFrame_of_proper x.g hx)]

theorem role_child (x a b : Pose) (hx : proper x.g = true) :
    compose (parentFrom x a) b = compose x (relative a b) := by
  rw [parentFrom,relative,pose_assoc x (inverse a) b (goodFrame_of_proper x.g hx)]

theorem parent_of_observed_child (p : RegisteredParent) (a : Pose) (ha : a ∈ children) :
    parentFrom (compose p.val a) a = p.val := by
  rw [parentFrom,pose_assoc p.val a (inverse a) (goodFrame_of_proper p.val.g p.property),
      child_inverse a ha,pose_right_identity p.val (goodFrame_of_proper p.val.g p.property)]

theorem parent_role_injective (x a b : Pose) (hx : proper x.g = true)
    (ha : a ∈ children) (hb : b ∈ children)
    (he : parentFrom x a = parentFrom x b) : a = b := by
  apply compose_left_cancel (parentFrom x a) a b (parentFrom_proper x a hx ha)
  rw [role_root x a hx ha,he,role_root x b hx hb]

#print axioms parentFrom_proper
#print axioms compose_child_proper
#print axioms role_root
#print axioms role_child
#print axioms parent_of_observed_child
#print axioms parent_role_injective
end F129.Geometry
