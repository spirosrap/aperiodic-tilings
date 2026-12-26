import ParentPartition
set_option warningAsError true
set_option maxRecDepth 8192
namespace F129.Geometry

def Point.residue (x : Point) : Point := ⟨x.x % 2,x.y % 2,x.z % 2,x.w % 2⟩

theorem add_even_residue (p q : Point) : (p.add (q.scale 2)).residue = p.residue := by
  cases p; cases q
  simp only [Point.add,Point.scale,Point.residue,Point.mk.injEq]
  omega

theorem parent_touch_phase {T : Tiling} (h : RegisteredLegal T)
    (p q : RegisteredParent) (hp : CompleteParent T p) (hq : CompleteParent T q)
    (x d : Point) (hx : x ∈ parentCells p.val) (hd : d ∈ dirs) (hy : x.add d ∈ parentCells q.val) :
    p.val.t.residue = q.val.t.residue := by
  by_cases he : p = q
  · rw [he]
  · obtain ⟨r,_,hr⟩ := List.mem_map.mp ((F129_exact_C1 _).mp (admitted_of_complete_touch h p q hp hq he x d hx hd hy))
    have eq : q.val = compose p.val (doubling r) := by rw [hr,relative_reconstruct _ _ p.property]
    have eqt := congrArg Pose.t eq
    change q.val.t = p.val.t.add (act p.val.g (r.t.scale 2)) at eqt
    rw [eqt,act_two,add_even_residue]

noncomputable def parentOwner {T : Tiling} (h : RegisteredLegal T) (c : Cell) : RegisteredParent :=
  Classical.choose (completePar_covers h c)

theorem owner_complete {T : Tiling} (h : RegisteredLegal T) (c : Cell) : CompleteParent T (parentOwner h c) :=
  (Classical.choose_spec (completePar_covers h c)).1

theorem owner_owns {T : Tiling} (h : RegisteredLegal T) (c : Cell) : c.val ∈ parentCells (parentOwner h c).val :=
  (Classical.choose_spec (completePar_covers h c)).2

def gridCell (z : Point) : Cell := ⟨⟨2*z.x+1,2*z.y+1,2*z.z+1,2*z.w+1⟩,by simp only [OddPoint]; omega⟩

theorem gridCell_surj (c : Cell) : ∃ z, gridCell z = c := by
  rcases c with ⟨⟨x,y,z,w⟩,hc⟩
  simp only [OddPoint] at hc
  refine ⟨⟨x/2,y/2,z/2,w/2⟩,Subtype.ext ?_⟩
  simp only [gridCell,Point.mk.injEq]
  omega

noncomputable def phaseAt {T : Tiling} (h : RegisteredLegal T) (z : Point) : Point :=
  (parentOwner h (gridCell z)).val.t.residue

theorem phaseAt_adjacent {T : Tiling} (h : RegisteredLegal T) (z z' : Point) (d : Point)
    (hd : d ∈ dirs) (he : (gridCell z).val.add d = (gridCell z').val) : phaseAt h z = phaseAt h z' := by
  apply parent_touch_phase h _ _ (owner_complete h _) (owner_complete h _) (gridCell z).val d (owner_owns h _) hd
  rw [he]; exact owner_owns h _

theorem int_constant {A : Type} (f : Int → A) (step : ∀ i, f i = f (i+1)) (i : Int) : f i = f 0 := by
  have hp : ∀ n : Nat, f (Int.ofNat n) = f 0 := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih =>
      have he : Int.ofNat (n+1) = Int.ofNat n + 1 := by rfl
      rw [he,← step,ih]
  have hn : ∀ n : Nat, f (Int.negSucc n) = f 0 := by
    intro n
    induction n with
    | zero => exact step (Int.negSucc 0)
    | succ n ih =>
      have he : Int.negSucc (n+1) + 1 = Int.negSucc n := by omega
      rw [step (Int.negSucc (n+1)),he,ih]
  cases i with
  | ofNat n => exact hp n
  | negSucc n => exact hn n

theorem phaseAt_constant {T : Tiling} (h : RegisteredLegal T) (x y z w : Int) :
    phaseAt h ⟨x,y,z,w⟩ = phaseAt h zero := by
  have hx := int_constant (fun a => phaseAt h ⟨a,y,z,w⟩) (fun i =>
    phaseAt_adjacent h ⟨i,y,z,w⟩ ⟨i+1,y,z,w⟩ ⟨2,0,0,0⟩ (by decide) (by
      simp only [gridCell,Point.add,Point.mk.injEq]; omega)) x
  have hy := int_constant (fun a => phaseAt h ⟨0,a,z,w⟩) (fun i =>
    phaseAt_adjacent h ⟨0,i,z,w⟩ ⟨0,i+1,z,w⟩ ⟨0,2,0,0⟩ (by decide) (by
      simp only [gridCell,Point.add,Point.mk.injEq]; omega)) y
  have hz := int_constant (fun a => phaseAt h ⟨0,0,a,w⟩) (fun i =>
    phaseAt_adjacent h ⟨0,0,i,w⟩ ⟨0,0,i+1,w⟩ ⟨0,0,2,0⟩ (by decide) (by
      simp only [gridCell,Point.add,Point.mk.injEq]; omega)) z
  have hw := int_constant (fun a => phaseAt h ⟨0,0,0,a⟩) (fun i =>
    phaseAt_adjacent h ⟨0,0,0,i⟩ ⟨0,0,0,i+1⟩ ⟨0,0,0,2⟩ (by decide) (by
      simp only [gridCell,Point.add,Point.mk.injEq]; omega)) w
  exact hx.trans (hy.trans (hz.trans hw))

noncomputable def commonResidue {T : Tiling} (h : RegisteredLegal T) : Point := phaseAt h zero

theorem completePar_phase {T : Tiling} (h : RegisteredLegal T) (p : RegisteredParent) (hp : CompleteParent T p) :
    p.val.t.residue = commonResidue h := by
  let a := centre
  have ha : a ∈ children := by decide
  have hb : (⟨1,1,1,1⟩ : Point) ∈ body := by decide
  let x := transform p.val (transform a ⟨1,1,1,1⟩)
  have hx : x ∈ cells (compose p.val a) := by
    rw [child_transport p.val a (goodFrame_of_proper _ p.property)]
    exact List.mem_map.mpr ⟨transform a ⟨1,1,1,1⟩,List.mem_map.mpr ⟨_,hb,rfl⟩,rfl⟩
  have hpar : x ∈ parentCells p.val := (parent_cover p.val (goodFrame_of_proper _ p.property) _).mpr ⟨a,ha,hx⟩
  have ho := every_cell_odd (compose p.val a) (goodFrame_of_proper _ (compose_child_proper _ a p.property ha)) x hx
  let c : Cell := ⟨x,ho⟩
  obtain ⟨z,hz⟩ := gridCell_surj c
  have he : parentOwner h c = p := completePar_disjoint h _ _ (owner_complete h c) hp x (owner_owns h c) hpar
  have phase := phaseAt_constant h z.x z.y z.z z.w
  change phaseAt h z = commonResidue h at phase
  unfold phaseAt at phase
  rw [hz,he] at phase
  exact phase

#print axioms parent_touch_phase
#print axioms phaseAt_constant
#print axioms completePar_phase
end F129.Geometry
