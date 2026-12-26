import Expansion
import ParentPhase
set_option warningAsError true
set_option maxRecDepth 8192
namespace F129.Geometry

def lift (r : Point) (p : Pose) : Pose := ⟨p.g,r.add (p.t.scale 2)⟩

theorem lift_expand_point (r : Point) (p : Pose) (c m : Point) :
    transform (lift r p) ((c.scale 2).add m) =
      ((transform p c).scale 2).add ((r.scale 2).add (act p.g m)) := by
  simp only [transform,lift]
  rw [act_add,act_two,scale_two_add,scale_two_add]
  cases (act p.g c); cases (act p.g m); cases r; cases p.t
  simp only [Point.add,Point.scale,Point.mk.injEq]
  omega

theorem parent_expansion (r : Point) (p : Pose) (hp : proper p.g = true) (x : Point) :
    x ∈ parentCells (lift r p) ↔ ∃ c, c ∈ cells p ∧ x ∈ expand r c := by
  constructor
  · intro hx
    obtain ⟨v,hv,he⟩ := List.mem_map.mp hx
    obtain ⟨c,hc,hv'⟩ := (doubledBody_expand v).mp hv
    obtain ⟨m,hm,hem⟩ := List.mem_map.mp hv'
    have hz : v = (c.scale 2).add m := by
      rw [← hem]; cases c; cases m; simp [Point.add,Point.scale,zero]
    refine ⟨transform p c,List.mem_map.mpr ⟨c,hc,rfl⟩,?_⟩
    refine List.mem_map.mpr ⟨act p.g m,micro_invariant _ hp _ hm,?_⟩
    rw [← lift_expand_point,← hz,he]
  · rintro ⟨c,hc,hx⟩
    obtain ⟨z,hz,hzc⟩ := List.mem_map.mp hc
    obtain ⟨m,hm,he⟩ := List.mem_map.mp hx
    let u := act (inverseFrame p.g) m
    have hu := micro_invariant _ (proper_inverse _ hp) _ hm
    have hmu : act p.g u = m := by
      change act p.g (act (inverseFrame p.g) m) = m
      rw [act_assoc _ _ _ (goodFrame_of_proper _ hp),right_frame_inverse _ hp,act_identity]
    let v := (z.scale 2).add u
    have hv : v ∈ doubledBody := (doubledBody_expand _).mpr ⟨z,hz,List.mem_map.mpr ⟨u,hu,by
      change (z.scale 2).add ((zero.scale 2).add u) = (z.scale 2).add u
      rw [show zero.scale 2 = zero by decide,zero_add_point]⟩⟩
    refine List.mem_map.mpr ⟨v,hv,?_⟩
    change transform p z = c at hzc
    rw [show v = (z.scale 2).add u from rfl,lift_expand_point,hmu,hzc,he]

theorem lift_injective (r : Point) (p q : Pose) (h : lift r p = lift r q) : p = q := by
  rcases p with ⟨g,p⟩
  rcases q with ⟨hframe,q⟩
  cases p; cases q; cases r
  simp only [lift,Point.add,Point.scale,Pose.mk.injEq,Point.mk.injEq] at h ⊢
  exact ⟨h.1,by omega,by omega,by omega,by omega⟩

theorem phase_anchor (p : Point) : ∃ k : Point, p = p.residue.add (k.scale 2) := by
  cases p with
  | mk x y z w =>
    refine ⟨⟨x/2,y/2,z/2,w/2⟩,?_⟩
    simp only [Point.residue,Point.add,Point.scale,Point.mk.injEq]
    omega

theorem completePar_lift {T : Tiling} (h : RegisteredLegal T) (p : RegisteredParent) (hp : CompleteParent T p) :
    ∃ q : Pose, proper q.g = true ∧ p.val = lift (commonResidue h) q := by
  obtain ⟨k,hk⟩ := phase_anchor p.val.t
  refine ⟨⟨p.val.g,k⟩,p.property,?_⟩
  have he := completePar_phase h p hp
  rw [he] at hk
  calc
    p.val = ⟨p.val.g,p.val.t⟩ := by cases p.val; rfl
    _ = lift (commonResidue h) ⟨p.val.g,k⟩ := congrArg (Pose.mk p.val.g) hk

theorem lift_relative (r : Point) (p q : Pose) (hp : proper p.g = true) :
    relative (lift r p) (lift r q) = doubling (relative p q) := by
  apply compose_left_cancel (lift r p) _ _ hp
  rw [relative_reconstruct (lift r p) (lift r q) (show proper (lift r p).g = true from hp)]
  have he := relative_reconstruct p q hp
  have ht := congrArg Pose.t he
  have hg := congrArg Pose.g he
  simp only [compose,lift,doubling,Pose.mk.injEq,act_two]
  refine ⟨hg.symm,?_⟩
  change p.t.add (act p.g (relative p q).t) = q.t at ht
  rw [← ht,scale_two_add,← add_assoc_point]

theorem micro_panel_table : dirs.all (fun d => micro.any (fun m => micro.any (fun n => m == d.add n))) = true := by decide

theorem fine_panel (r c d : Point) (hd : d ∈ dirs) :
    ∃ x, x ∈ expand r c ∧ x.add d ∈ expand r (c.add d) := by
  have h := List.all_eq_true.mp micro_panel_table d hd
  obtain ⟨m,hm,h⟩ := List.any_eq_true.mp h
  obtain ⟨n,hn,he⟩ := List.any_eq_true.mp h
  have heq : m = d.add n := beq_iff_eq.mp he
  refine ⟨(c.scale 2).add ((r.scale 2).add m),List.mem_map.mpr ⟨m,hm,rfl⟩,List.mem_map.mpr ⟨n,hn,?_⟩⟩
  rw [heq]
  cases c; cases r; cases d; cases n
  simp only [Point.add,Point.scale,Point.mk.injEq]
  omega

theorem adjacent_has_panel (a b : Pose) (ha : proper a.g = true) (h : adjacent a b = true) :
    ∃ x, x ∈ cells a ∧ ∃ d, d ∈ dirs ∧ x.add d ∈ cells b := by
  obtain ⟨y,hy,hb⟩ := (adjacent_iff a b).mp h
  obtain ⟨z,hz,hzy⟩ := List.mem_map.mp hy
  unfold skin at hz
  have hz' := (List.mem_filter.mp (List.mem_eraseDups.mp hz)).1
  obtain ⟨v,hv,hz''⟩ := List.mem_flatMap.mp hz'
  obtain ⟨d,hd,he⟩ := List.mem_map.mp hz''
  change transform a z = y at hzy
  refine ⟨transform a v,List.mem_map.mpr ⟨v,hv,rfl⟩,act a.g d,dirs_invariant _ ha _ hd,?_⟩
  rw [← transform_add_dir,he,hzy]
  exact hb

theorem adjacent_of_panel (a b : Pose) (ha : proper a.g = true) (hn : ¬ ∃ c, c ∈ cells a ∧ c ∈ cells b)
    (x d : Point) (hx : x ∈ cells a) (hd : d ∈ dirs) (hy : x.add d ∈ cells b) : adjacent a b = true := by
  obtain ⟨z,hz,hzx⟩ := List.mem_map.mp hx
  let d' := act (inverseFrame a.g) d
  have hd' := dirs_invariant _ (proper_inverse _ ha) _ hd
  have he : act a.g d' = d := by
    change act a.g (act (inverseFrame a.g) d) = d
    rw [act_assoc _ _ _ (goodFrame_of_proper _ ha),right_frame_inverse _ ha,act_identity]
  change transform a z = x at hzx
  have heq : transform a (z.add d') = x.add d := by rw [transform_add_dir,hzx,he]
  have hznot : z.add d' ∉ body := by
    intro mem
    exact hn ⟨x.add d,List.mem_map.mpr ⟨_,mem,heq⟩,hy⟩
  have skinmem : z.add d' ∈ skin := by
    unfold skin
    apply List.mem_eraseDups.mpr
    apply List.mem_filter.mpr
    exact ⟨List.mem_flatMap.mpr ⟨z,hz,List.mem_map.mpr ⟨d',hd',rfl⟩⟩,by simpa using hznot⟩
  exact (adjacent_iff a b).mpr ⟨x.add d,List.mem_map.mpr ⟨_,skinmem,heq⟩,hy⟩

#print axioms parent_expansion
#print axioms lift_relative
#print axioms fine_panel
#print axioms adjacent_has_panel
#print axioms adjacent_of_panel
end F129.Geometry
