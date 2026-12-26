import Concrete
set_option warningAsError true
set_option maxRecDepth 8192
set_option maxHeartbeats 3000000
namespace F129.Geometry

def crossChildren (p : Pose) : List (Pose × Pose) :=
  children.flatMap fun a => children.map fun b => (a, compose (doubling p) b)

def forwardCheck (p : Pose) : Bool :=
  (crossChildren p).all fun (a,b) => a != b && legal pstar a b

/-- First exact representative only. This is not the full forward C1 test. -/
theorem forward_first : forwardCheck pstar[0]! = true := by decide +kernel

theorem forward_first_universal (a b : Pose) (h : (a,b) ∈ crossChildren pstar[0]!) :
    a != b ∧ legal pstar a b = true := by
  have h' := List.all_eq_true.mp forward_first (a,b) h
  simpa only [Bool.and_eq_true] using h'

def pilotLeft : Pose := children[2]!
def pilotRight : Pose := compose (doubling pstar[0]!) children[12]!
def pilotRequired : Pose := ⟨⟨1,2,4,-3⟩,zero⟩

/-- A broken forward language: erase one actually required child contact.
    This is a deliberately local negative control, not a new candidate. -/
theorem broken_required_contact :
    touching pilotLeft pilotRight = true ∧
    relative pilotLeft pilotRight = pilotRequired ∧
    legal (pstar.filter (· != pilotRequired)) pilotLeft pilotRight = false := by
  decide +kernel

#print axioms forward_first
#print axioms forward_first_universal
#print axioms broken_required_contact
end F129.Geometry
