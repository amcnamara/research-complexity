import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ProductSensors

theorem midpoint (x d t : ℝ) (h : d ^ 2 ≤ t * (x + d) ^ 2) :
    (1 - t) * (x + d) ^ 2 ≤ x * (x + 2*d) := by
  linarith

theorem posterior (a b c k : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (h : 3 * b ^ 2 ≤ 4 * a * c) :
    (1 + k) * (k * b) ≤ k ^ 4 * a + k * b + c := by
  have h₁ : (k^2 * b)^2 ≤ (k^4 * a + c)^2 := by
    have hx : b ^ 2 ≤ 4 * a * c := by nlinarith [sq_nonneg b]
    nlinarith only [mul_le_mul_of_nonneg_left hx (sq_nonneg (k^2)),
      sq_nonneg (k^4 * a - c)]
  have h₂ : k^2 * b ≤ k^4 * a + c := by
    have hs : 0 ≤ k^4 * a + c := add_nonneg (mul_nonneg (pow_nonneg (sq_nonneg k) 2 |>.trans_eq (by ring)) ha) hc
    nlinarith
  linarith

#print axioms midpoint
#print axioms posterior

end ProductSensors
