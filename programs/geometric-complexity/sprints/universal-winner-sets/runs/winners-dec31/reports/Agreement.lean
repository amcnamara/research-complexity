import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace ContactAgreement

/-- One disjoint coordinate, with function values x^2 and y^2. -/
theorem oneBit (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    3 * ((x^2 + y^2)^3 + 4*x^6) ≤ 4 * (2*x^3 + y^3)^2 := by
  have hi : 0 ≤ (x-y)^4 * (x^2 + 4*x*y + y^2) := by positivity
  linarith only [hi]

/-- Combining the cap for a fixed partition with the product-law estimate. -/
theorem interpolate (a c p q : ℝ) (ha : 0 ≤ a) (hc : a ≤ c)
    (h : a^3 ≤ (p*q)^2) : a^4 ≤ c * (p*q)^2 := by
  calc
    a^4 = a * a^3 := by ring
    _ ≤ c * (p*q)^2 := mul_le_mul hc h (by positivity) (ha.trans hc)

/-- The extra slots spend one unit of the coefficient on false positives. -/
theorem reserve (r M F V : ℝ) :
    M + (r-1)*F + V + (F-V) = M + r*F := by ring

theorem nonnegative (V F : ℝ) (h : V ≤ F) : 0 ≤ F-V := sub_nonneg.mpr h

/-- Upper minus lower slack at the only changing compensator. -/
theorem change (F V : ℝ) : F-V-F = -V := by ring

/-- Group before taking positive parts. -/
theorem both (v : ℝ) (hv : 0 ≤ v) :
    (max v 0, max (v + (-v)) 0) = (v, 0) ∧
    (max (v + (-v)) 0, max v 0) = (0, v) := by
  simp [max_eq_left hv]

#print axioms oneBit
#print axioms interpolate
#print axioms reserve
#print axioms nonnegative
#print axioms change
#print axioms both
end ContactAgreement
