import UGeometryRows
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

namespace F129.Geometry
open F129.Resolution

def hitsOf (hits : List CheckedHit) := hits.map (fun e => e.val.2)
def clashesOf (clashes : List CheckedConflict) := clashes.map (fun e => (e.val.1,e.val.2.1))
def rolesOf (rows : List CheckedRole) := rows.map (fun e => e.val.entry)
def flagsOf (rows : List CheckedRole) := rows.map (fun e => e.val.flag)

def boundsCheck (hit : List (List Nat)) (clash : List (Nat×Nat)) : Bool :=
  (coverFormula hit clash).all (fun cl => cl.all (fun l => l.natAbs ≤ 129))
def roleBoundsCheck (roles : List (Nat×List Nat)) : Bool :=
  roles.all (fun r => decide (129 < r.1) && r.2.all (fun i => decide (0 < i ∧ i ≤ 129)))
def uniqueFlagsCheck (roles : List (Nat×List Nat)) : Bool :=
  roles.all (fun r => roles.all (fun s => r.1 != s.1 || r == s))

def assembleU (hits : List CheckedHit) (clashes : List CheckedConflict) (rows : List CheckedRole)
    (hflags : flagsOf rows = slots)
    (hb : boundsCheck (hitsOf hits) (clashesOf clashes) = true)
    (hrb : roleBoundsCheck (rolesOf rows) = true)
    (hu : uniqueFlagsCheck (rolesOf rows) = true) : UData where
  nb := nb
  slot := slot
  hit := hitsOf hits
  clash := clashesOf clashes
  roles := rolesOf rows
  N := 129
  cover := by
    intro ids hi
    obtain ⟨e,_,rfl⟩ := List.mem_map.mp hi
    exact ⟨e.val.1,hit_sound _ _ e.property⟩
  conflict := by
    intro p hp
    obtain ⟨e,_,rfl⟩ := List.mem_map.mp hp
    exact conflict_sound _ _ e.val.2.2 e.property
  roleComplete := by
    intro a ha
    rw [← slots_cover,← hflags] at ha
    obtain ⟨f,hf,he⟩ := List.mem_map.mp ha
    obtain ⟨e,he',hef⟩ := List.mem_map.mp hf
    refine ⟨e.val.entry,List.mem_map.mpr ⟨e,he',rfl⟩,?_⟩
    change slot e.val.flag = a
    rwa [hef]
  roleSound := by
    intro r hr
    obtain ⟨e,_,rfl⟩ := List.mem_map.mp hr
    exact e.val.flag_sound e.property
  badSound := by
    intro r hr i hi
    obtain ⟨e,_,rfl⟩ := List.mem_map.mp hr
    exact e.val.bad_sound e.property i hi
  badComplete := by
    intro r hr q hq b hb hbad
    obtain ⟨e,_,rfl⟩ := List.mem_map.mp hr
    exact e.val.bad_complete e.property q hq b hb hbad
  bounds := by
    intro c hc l hl
    exact of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp hb c hc) l hl)
  rolebounds := by
    intro r hr
    have h := List.all_eq_true.mp hrb r hr
    simp only [Bool.and_eq_true,decide_eq_true_eq] at h
    exact ⟨h.1,fun i hi => of_decide_eq_true (List.all_eq_true.mp h.2 i hi)⟩
  uniqueFlags := by
    intro r s hr hs he
    have h := List.all_eq_true.mp (List.all_eq_true.mp hu r hr) s hs
    simp [he] at h
    exact h

#print axioms assembleU
end F129.Geometry
