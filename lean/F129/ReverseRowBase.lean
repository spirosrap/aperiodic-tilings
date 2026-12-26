import ReverseWitness
set_option warningAsError true
namespace F129.Geometry
abbrev CheckedReverse := { c : ReverseCert // c.check = true }

theorem checked_row_sound (row : List CheckedReverse) (a b r : Pose)
    (eq : row.map (fun c => c.val.pose) =
      pstar.map (fun s => compose (compose a s) (inverse b)))
    (hr : r ∈ pstar)
    (h : ParentAdmitted (compose (compose a r) (inverse b))) :
    GoodParent (compose (compose a r) (inverse b)) := by
  have hm : compose (compose a r) (inverse b) ∈ row.map (fun c => c.val.pose) := by
    rw [eq]
    exact List.mem_map.mpr ⟨r,hr,rfl⟩
  obtain ⟨c,hc,he⟩ := List.mem_map.mp hm
  exact he ▸ c.val.sound c.property (he.symm ▸ h)

#print axioms checked_row_sound
end F129.Geometry
