import Std

namespace BoundaryCheck

/-- The two Booleans indicate rows unused by the original matching.
    An auxiliary edge uses both, or one private vertex takes either row. -/
def auxiliary (p q : Int) : Bool → Bool → Int
  | false, false => 0
  | true, false | false, true => max 0 q
  | true, true => max (max 0 q) p

def entry (a b c d : Int) : Bool → Bool → Int
  | false, false => a
  | true, false => b
  | false, true => c
  | true, true => d

theorem table (a b c d : Int) (s t : Bool) :
    let k := a + d - b - c
    let p := max 0 k
    let q := max 0 (-k)
    let u := b - a - q
    let v := c - a - q
    a + (if s then u else 0) + (if t then v else 0) + auxiliary p q s t
      = entry a b c d s t := by
  cases s <;> cases t <;> simp only [auxiliary, entry, Bool.false_eq_true, ↓reduceIte] <;> omega

/-- Source formula for designated exits after eliminating the bit.
    The two shared edges cannot occur together. -/
theorem exitWeights (l r k : Int) :
    let a := l + min 0 k
    let b := r + min 0 k
    max a l = l ∧ max b r = r ∧
      max (max (a + b) (l + b)) (max (a + r) (l + r + k)) = l + r + k := by
  dsimp only
  omega

/-- x is the bit, y its designated choice, z the edge to this incidence's spare. -/
def reward (x y z : Bool) : Int :=
  (if x then 1 else 0) + (if y then 2 else 0) -
    (if x && y then 2 else 0) + (if z then 1 else 0)

theorem incidence : ∀ x y z : Bool, ¬(y = true ∧ z = true) →
    reward x y z ≤ 2 ∧ (reward x y z = 2 ↔ y = (!x) ∧ z = x) := by
  decide

theorem sharedSpare : ∀ x y z x' y' z' : Bool,
    ¬(y = true ∧ z = true) → ¬(y' = true ∧ z' = true) →
    ¬(z = true ∧ z' = true) → reward x y z + reward x' y' z' = 4 →
    ¬(x = true ∧ x' = true) := by
  decide

#print axioms table
#print axioms exitWeights
#print axioms incidence
#print axioms sharedSpare

end BoundaryCheck
