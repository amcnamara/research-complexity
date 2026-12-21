import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace PoolTradeoff

-- Expected conditional charge on a cell, with the three normalized errors.
theorem cell (x y z : ℝ) :
    (x+y+z)^2 ≤ 3*(x^2+y^2+z^2) := by
  nlinarith [sq_nonneg (x-y), sq_nonneg (x-z), sq_nonneg (y-z)]

-- The two population residuals agree on their linear Taylor term.
theorem average (a b r₁ r₂ r₃ : ℝ) :
    ((a+b+r₁)+(a+b*3/2+r₂))/2 - (a+b*5/4+r₃) = (r₁+r₂)/2-r₃ := by
  ring

-- Keep both selection charges at the intended normalized budget.
theorem budget (B a b : ℝ) (hb : 0 ≤ b) (ha : a^2 ≤ 1)
    (h : B*a^2 = b) :
    B*a^2*(1+B*a^2) + B*a^4*(1+B) ≤ 2*b*(1+b) := by
  calc
    _ = b*(1+b) + b*a^2 + b^2 := by rw [← h]; ring
    _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_left ha hb]

-- Conversion from count divergence per shot to normalized exposure.
theorem replacement (n t : ℝ) (hn : 0 < n) (ht : 1 ≤ t) :
    (t/n)^2 / t^4 ≤ (t/n)/n := by
  have hp : 0 < t := by linarith
  have h : 1 ≤ t^3 := by simpa using pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 1) ht 3
  calc
    _ = ((t/n)/n) / t^3 := by field_simp; ring
    _ ≤ _ := div_le_self (by positivity) h

#print axioms cell
#print axioms average
#print axioms budget
#print axioms replacement
end PoolTradeoff
