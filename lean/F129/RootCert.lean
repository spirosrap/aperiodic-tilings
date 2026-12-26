import ActualCover
set_option warningAsError true
namespace F129.Geometry
inductive RootCert where
  | positive (r : Pose)
  | overlap (r : Pose) (c : Point)
  | forbidden (r : Pose) (y : Point)
  deriving Repr

def RootCert.pose : RootCert → Pose
  | .positive r | .overlap r _ | .forbidden r _ => r
def RootCert.result : RootCert → Bool
  | .positive _ => true
  | _ => false
def RootCert.check : RootCert → Bool
  | .positive r => legal pstar root r
  | .overlap r c => r != root && (cells root).contains c && (cells r).contains c
  | .forbidden r y => r != root && (exterior root).contains y &&
      (cells r).contains y && !pstar.contains r

theorem RootCert.sound (c : RootCert) (h : c.check = true) :
    legal pstar root c.pose = c.result := by
  cases c with
  | positive r => exact h
  | overlap r x =>
    change legal pstar root r = false
    simp only [RootCert.check,Bool.and_eq_true,List.contains_iff_mem] at h
    obtain ⟨⟨hne,hx⟩,hy⟩ := h
    cases hl : legal pstar root r with
    | false => rfl
    | true =>
      rcases (legal_iff pstar root r).mp hl with heq|⟨hdis,_⟩
      · rw [← heq] at hne
        simp at hne
      · exact False.elim (hdis ⟨x,hx,hy⟩)
  | forbidden r y =>
    change legal pstar root r = false
    simp only [RootCert.check,Bool.and_eq_true,List.contains_iff_mem] at h
    obtain ⟨⟨⟨hne,he⟩,hy⟩,hn⟩ := h
    cases hl : legal pstar root r with
    | false => rfl
    | true =>
      rcases (legal_iff pstar root r).mp hl with heq|⟨_,hbad|hgood⟩
      · rw [← heq] at hne
        simp at hne
      · exact False.elim (hbad ⟨y,he,hy⟩)
      · rw [relative_root] at hgood
        have ht := List.contains_iff_mem.mpr hgood
        rw [ht] at hn
        simp at hn

theorem certified_pair {a b : Pose} (ha : proper a.g = true) (c : RootCert)
    (hc : c.check = true) (hp : c.pose = relative a b) :
    legal pstar a b = c.result := by
  rw [legality_normalize pstar a b ha,← hp]
  exact c.sound hc

#print axioms RootCert.sound
#print axioms certified_pair
end F129.Geometry
