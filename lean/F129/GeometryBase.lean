import Std
set_option warningAsError true

namespace F129.Geometry

structure Point where
  x : Int
  y : Int
  z : Int
  w : Int
  deriving DecidableEq, BEq, ReflBEq, LawfulBEq, Repr, Inhabited

abbrev Frame := Point

structure Pose where
  g : Frame
  t : Point
  deriving DecidableEq, BEq, ReflBEq, LawfulBEq, Repr, Inhabited

def zero : Point := ⟨0,0,0,0⟩
def identity : Frame := ⟨1,2,3,4⟩
def root : Pose := ⟨identity,zero⟩

def Point.add (a b : Point) : Point :=
  ⟨a.x+b.x,a.y+b.y,a.z+b.z,a.w+b.w⟩
def Point.neg (a : Point) : Point := ⟨-a.x,-a.y,-a.z,-a.w⟩
def Point.scale (n : Int) (a : Point) : Point := ⟨n*a.x,n*a.y,n*a.z,n*a.w⟩
def Point.list (p : Point) : List Int := [p.x,p.y,p.z,p.w]
def Point.component (p : Point) (i : Nat) : Int :=
  match i with
  | 1 => p.x | 2 => p.y | 3 => p.z | 4 => p.w | _ => 0
def signedComponent (p : Point) (i : Int) : Int :=
  if i < 0 then -(p.component i.natAbs) else p.component i.natAbs

def act (g p : Point) : Point :=
  ⟨signedComponent p g.x, signedComponent p g.y,
   signedComponent p g.z, signedComponent p g.w⟩

def compose (p q : Pose) : Pose :=
  ⟨act p.g q.g, p.t.add (act p.g q.t)⟩

def inverseFrame (g : Frame) : Frame :=
  let axis (j : Nat) : Int :=
    if g.x.natAbs == j then if g.x < 0 then -1 else 1 else
    if g.y.natAbs == j then if g.y < 0 then -2 else 2 else
    if g.z.natAbs == j then if g.z < 0 then -3 else 3 else
    if g.w.natAbs == j then if g.w < 0 then -4 else 4 else 0
  ⟨axis 1,axis 2,axis 3,axis 4⟩

def inverse (p : Pose) : Pose :=
  let g := inverseFrame p.g
  ⟨g, (act g p.t).neg⟩

def relative (p q : Pose) : Pose := compose (inverse p) q

def proper (g : Frame) : Bool :=
  let l := g.list
  let abs := l.map Int.natAbs
  let inv := (l.zipIdx).foldl (fun k (a,i) =>
    k + ((l.drop (i+1)).filter (fun b => a.natAbs > b.natAbs)).length) 0
  abs.all (fun a => a ≥ 1 && a ≤ 4) &&
    abs.eraseDups.length == 4 &&
    (inv + (l.filter (· < 0)).length) % 2 == 0

def grid (xs : List Int) : List Point :=
  xs.flatMap fun x => xs.flatMap fun y => xs.flatMap fun z => xs.map fun w => ⟨x,y,z,w⟩

/-- Odd doubled centres of the fifteen unit cells. -/
def body : List Point := (grid [1,3]).filter (· != ⟨3,3,3,3⟩)
def doubledBody : List Point := (grid [1,3,5,7]).filter fun p =>
  !(p.x ≥ 5 && p.y ≥ 5 && p.z ≥ 5 && p.w ≥ 5)
def cells (p : Pose) : List Point :=
  body.map fun c => (act p.g c).add (p.t.scale 2)

def dirs : List Point :=
  [⟨2,0,0,0⟩,⟨-2,0,0,0⟩,⟨0,2,0,0⟩,⟨0,-2,0,0⟩,
   ⟨0,0,2,0⟩,⟨0,0,-2,0⟩,⟨0,0,0,2⟩,⟨0,0,0,-2⟩]

def skin : List Point :=
  ((body.flatMap fun c => dirs.map (c.add)).filter (!body.contains ·)).eraseDups

def exterior (p : Pose) : List Point :=
  skin.map fun c => (act p.g c).add (p.t.scale 2)

def overlap (a b : Pose) : Bool := (cells a).any (cells b).contains
def adjacent (a b : Pose) : Bool := (exterior a).any (cells b).contains

def touching (a b : Pose) : Bool := !overlap a b && adjacent a b

def legal (P : List Pose) (a b : Pose) : Bool :=
  a == b || (!overlap a b && (!adjacent a b || P.contains (relative a b)))

def doubling (p : Pose) : Pose := ⟨p.g,p.t.scale 2⟩

def coversSame (xs ys : List Point) : Bool :=
  xs.length == xs.eraseDups.length && ys.length == ys.eraseDups.length &&
  xs.length == ys.length && xs.all ys.contains && ys.all xs.contains

end F129.Geometry
