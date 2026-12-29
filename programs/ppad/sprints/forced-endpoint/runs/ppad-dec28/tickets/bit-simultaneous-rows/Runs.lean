import Std

namespace Simultaneous

def gate (x y a b : Bool) := (x || y) && !(a || b)

def rise (x y : Bool) := (!x && y).toNat

-- Arguments at i,j,a,b. If the value at i is one it excludes
-- the value at a, separated from it by p-q.
theorem cover :
    ∀ x y a b : Bool, (x = true → a = false) → (y = true → b = false) →
    let u := gate x y a b
    (x || y).toNat = u.toNat + rise u x + rise u y := by decide

-- A rise over i forces a fall over i starting b steps later.
-- The final argument is the value at i+b.
theorem translated :
    ∀ x y a b r : Bool, (x = true → a = false) → (x = true → r = false) →
    rise (gate x y a b) x ≤ rise r b := by decide

theorem difference :
    ∀ x y : Bool, rise x y + x.toNat = rise y x + y.toNat := by decide

-- Bounds for the three summands on the right of the elimination.
theorem strictTop (a b i j q : Int) (hq : 0 < q) (hi : i < q) (hj : j < q) :
    let t := max 0 a + max 0 b
    t < q + t ∧ b + max 0 i + max 0 a < q + t ∧
      a + max 0 j + max 0 b < q + t := by
  dsimp
  omega

-- Three coincidences of delays. The arguments are bits at the
-- corresponding translates identified in runs.md.
theorem splitXor :
    ∀ x y : Bool, (x ^^ y) = true → (x && y) = false := by decide

theorem coverPair :
    ∀ x y : Bool, ((x || !y) && y) = ((x || !y) ^^ y ^^ true) := by decide

theorem equalPair :
    ∀ x y : Bool, ((x || !y) ^^ y) = false → x = true := by decide

#print axioms cover
#print axioms translated
#print axioms difference
#print axioms strictTop
#print axioms splitXor
#print axioms coverPair
#print axioms equalPair

end Simultaneous
