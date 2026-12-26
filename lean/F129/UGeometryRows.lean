import UBridge
import RootCert
set_option warningAsError true
set_option maxRecDepth 16384
namespace F129.Geometry
abbrev CheckedRoot := { c : RootCert // c.check = true }
def nb (i : Nat) : Pose := pstar[i-1]!
def slot (i : Nat) : Pose := children[i-130]!
def indices : List Nat := (List.range 129).map (·+1)
def slots : List Nat := (List.range 16).map (·+130)
theorem indices_cover : indices.map nb = pstar := by decide +kernel
theorem slots_cover : slots.map slot = children := by decide +kernel
theorem indices_pos : indices.all (· > 0) = true := by decide
theorem nb_mem (i : Nat) (hi : i ∈ indices) : nb i ∈ pstar := by
  rw [← indices_cover]; exact List.mem_map.mpr ⟨i,hi,rfl⟩
theorem slot_mem (i : Nat) (hi : i ∈ slots) : slot i ∈ children := by
  rw [← slots_cover]; exact List.mem_map.mpr ⟨i,hi,rfl⟩

def hitCheck (c : Point) (ids : List Nat) : Bool := skin.contains c &&
  indices.all (fun i => !(cells (nb i)).contains c || ids.contains i)
theorem hit_sound (c : Point) (ids : List Nat) (h : hitCheck c ids = true) :
    c ∈ skin ∧ ∀ r, r ∈ pstar → c ∈ cells r → ∃ i, i ∈ ids ∧ 0 < i ∧ nb i = r := by
  simp only [hitCheck,Bool.and_eq_true] at h
  obtain ⟨hc,hh⟩ := h
  refine ⟨List.contains_iff_mem.mp hc,?_⟩
  intro r hr hcell
  rw [← indices_cover] at hr
  obtain ⟨i,hi,he⟩ := List.mem_map.mp hr
  have hv := List.all_eq_true.mp hh i hi
  rw [he,List.contains_iff_mem.mpr hcell] at hv
  simp at hv
  exact ⟨i,hv,of_decide_eq_true (List.all_eq_true.mp indices_pos i hi),he⟩

def conflictCheck (i j : Nat) (r : RootCert) : Bool :=
  indices.contains i && indices.contains j && r.pose == relative (nb i) (nb j) && !r.result

theorem conflict_sound (i j : Nat) (c : CheckedRoot) (h : conflictCheck i j c.val = true) :
    0 < i ∧ 0 < j ∧ nb i ∈ pstar ∧ legal pstar (nb i) (nb j) = false := by
  simp only [conflictCheck,Bool.and_eq_true,List.contains_iff_mem,beq_iff_eq] at h
  obtain ⟨⟨⟨hi,hj⟩,he⟩,hf⟩ := h
  have hm := nb_mem i hi
  exact ⟨of_decide_eq_true (List.all_eq_true.mp indices_pos i hi),of_decide_eq_true (List.all_eq_true.mp indices_pos j hj),hm,
    (certified_pair (List.all_eq_true.mp contact_frames _ hm) c.val c.property he).trans (by cases hres : c.val.result <;> simp_all)⟩

structure BadEntry where
  id : Nat
  b : Nat
  cert : CheckedRoot

def BadEntry.check (a : Pose) (e : BadEntry) : Bool :=
  indices.contains e.id && slots.contains e.b &&
  e.cert.val.pose == relative (relative a (slot e.b)) (nb e.id) && !e.cert.val.result

theorem BadEntry.sound (a : Pose) (ha : a ∈ children) (e : BadEntry) (h : e.check a = true) :
    nb e.id ∈ pstar ∧ ∃ b, b ∈ children ∧ legal pstar (relative a b) (nb e.id) = false := by
  simp only [BadEntry.check,Bool.and_eq_true,List.contains_iff_mem,beq_iff_eq] at h
  obtain ⟨⟨⟨hi,hb⟩,he⟩,hf⟩ := h
  have hm := slot_mem e.b hb
  exact ⟨nb_mem e.id hi,slot e.b,hm,
    (certified_pair (relative_child_proper a _ ha hm) e.cert.val e.cert.property he).trans (by cases hres : e.cert.val.result <;> simp_all)⟩

structure GoodEntry where
  id : Nat
  certs : List CheckedRoot

def GoodEntry.check (a : Pose) (e : GoodEntry) : Bool :=
  (e.certs.map (fun c => c.val.pose)) == (children.map fun b => relative (relative a b) (nb e.id)) &&
  e.certs.all (fun c => c.val.result)

theorem GoodEntry.sound (a : Pose) (ha : a ∈ children) (e : GoodEntry) (h : e.check a = true) :
    ∀ b, b ∈ children → legal pstar (relative a b) (nb e.id) = true := by
  simp only [GoodEntry.check,Bool.and_eq_true,beq_iff_eq] at h
  intro b hb
  have hm : relative (relative a b) (nb e.id) ∈ e.certs.map (fun c => c.val.pose) := by
    rw [h.1]; exact List.mem_map.mpr ⟨b,hb,rfl⟩
  obtain ⟨c,hc,he⟩ := List.mem_map.mp hm
  exact (certified_pair (relative_child_proper a b ha hb) c.val c.property he).trans
    (List.all_eq_true.mp h.2 c hc)

structure RoleRow where
  flag : Nat
  bad : List BadEntry
  good : List GoodEntry

def RoleRow.entry (r : RoleRow) : Nat × List Nat := (r.flag,r.bad.map BadEntry.id)
def RoleRow.check (r : RoleRow) : Bool :=
  slots.contains r.flag && (r.bad.all (BadEntry.check (slot r.flag))) &&
  (r.good.all (GoodEntry.check (slot r.flag))) &&
  indices.all (fun i => (r.bad.map BadEntry.id).contains i || (r.good.map GoodEntry.id).contains i)

theorem RoleRow.flag_sound (r : RoleRow) (h : r.check = true) : slot r.flag ∈ children := by
  simp only [RoleRow.check,Bool.and_eq_true,List.contains_iff_mem] at h
  exact slot_mem r.flag h.1.1.1

theorem RoleRow.bad_sound (r : RoleRow) (h : r.check = true) (i : Nat) (hi : i ∈ r.entry.2) :
    nb i ∈ pstar ∧ ∃ b, b ∈ children ∧ legal pstar (relative (slot r.entry.1) b) (nb i) = false := by
  simp only [RoleRow.check,Bool.and_eq_true,List.contains_iff_mem] at h
  obtain ⟨e,he,rfl⟩ := List.mem_map.mp hi
  exact e.sound _ (slot_mem _ h.1.1.1) (List.all_eq_true.mp h.1.1.2 e he)

theorem RoleRow.bad_complete (r : RoleRow) (h : r.check = true) (q : Pose) (hq : q ∈ pstar)
    (b : Pose) (hb : b ∈ children) (hbad : legal pstar (relative (slot r.entry.1) b) q = false) :
    ∃ i, i ∈ r.entry.2 ∧ nb i = q := by
  rw [← indices_cover] at hq
  obtain ⟨i,hi,he⟩ := List.mem_map.mp hq
  simp only [RoleRow.check,Bool.and_eq_true,List.contains_iff_mem] at h
  have hv := List.all_eq_true.mp h.2 i hi
  simp only [Bool.or_eq_true,List.contains_iff_mem] at hv
  rcases hv with hm|hm
  · exact ⟨i,hm,he⟩
  · obtain ⟨e,he',hid⟩ := List.mem_map.mp hm
    have elegal := e.sound _ (slot_mem _ h.1.1.1) (List.all_eq_true.mp h.1.2 e he') b hb
    rw [hid,he] at elegal
    change legal pstar (relative (slot r.entry.1) b) q = true at elegal
    rw [hbad] at elegal
    contradiction

abbrev CheckedHit := { e : Point × List Nat // hitCheck e.1 e.2 = true }
abbrev CheckedConflict := { e : Nat × Nat × CheckedRoot // conflictCheck e.1 e.2.1 e.2.2.val = true }
abbrev CheckedRole := { e : RoleRow // e.check = true }
#print axioms hit_sound
#print axioms conflict_sound
#print axioms BadEntry.sound
#print axioms GoodEntry.sound
#print axioms RoleRow.bad_complete
#print axioms RoleRow.bad_sound
end F129.Geometry
