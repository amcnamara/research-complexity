import Mathlib.Data.Int.Basic

namespace MarginalTrades

/-- If a {0,1}-valued function has a constant nonzero first
    difference along one coordinate, every setting of that coordinate
    has a constant value across the residual product. -/
theorem rigid {Q R : Type*} (f : Q → R → ℤ)
    (binary : ∀ q r, f q r = 0 ∨ f q r = 1)
    (flat : ∀ i j x y, f i x - f j x = f i y - f j y)
    (i j : Q) (x : R) (change : f i x ≠ f j x) :
    ∀ q y, f q y = f q x := by
  intro q y
  have ix := binary i x
  have jx := binary j x
  have iy := binary i y
  have jy := binary j y
  have cross := flat i j x y
  have same := flat q i x y
  omega

#print axioms rigid

end MarginalTrades
