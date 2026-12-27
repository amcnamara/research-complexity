import Std

/-! Sparse XOR junctions and the two-letter generation comparison. -/
namespace Junction

def l (a b : Bool) := a && !b
def r (a b : Bool) := !a && b

theorem splitMerge : ∀ a b : Bool, (l a b || r a b) = (a ^^ b) := by decide

def step (i j : Nat) := i ≤ j ∧ j ≤ i+1

/-- Verify the expansion and the last two steps of both corridors. -/
theorem corners (p d : Nat) (hd : 5 ≤ d) :
    step p p ∧ step p (p+1) ∧
    step (p+1) (p+2) ∧ step (p+2) (p+2) ∧ step (p+2) (p+3) ∧
    step p (p+1) ∧ step (p+1) (p+1) ∧
    step (p+d-3) (p+d-2) ∧ step (p+d-2) (p+d-2) ∧
    step (p+d-2) (p+d-1) := by
  unfold step
  omega

theorem separation (p d j : Nat) (hj : 3 ≤ j) (h : j ≤ d-2) :
    p+1 < p+j-1 ∧ p+j < p+(d-2)+1 ∧
    (p+j = p+(d-2) → j = d-2) := by omega

/-- The shared lane carries l in both descriptions at the last row. -/
theorem meeting (p d : Nat) (hd : 5 ≤ d) :
    p+d-2 = p+(d-2) ∧ step (p+d-2) (p+d-2) ∧
    step (p+d-2) (p+(d-2)+1) ∧ p+d-1 = p+(d-2)+1 := by
  unfold step
  omega

def label (t a : Bool) (c : Bool) : Bool := if t then c == a else c && a

def available (t b : Bool) (c : Bool) : Bool := if t then c == b else (!c || !b)

def violation (t a b : Bool) := if t then a ^^ b else a && b

theorem forced : ∀ t a b c : Bool,
    label t a c && !(available t b c) → violation t a b := by decide

theorem child : ∀ t a b c : Bool,
    (if t then c == a else (!a || c)) && available t b c → !violation t a b := by decide

#print axioms splitMerge
#print axioms corners
#print axioms separation
#print axioms meeting
#print axioms forced
#print axioms child
end Junction
