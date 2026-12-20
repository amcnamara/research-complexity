import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OneSibling

/-- A true strong direction missing from the frame yields a strict test. -/
theorem witness (obs model penalty noise k : ℝ)
    (hk : 0 < k) (h0 : 0 ≤ obs)
    (ho : obs ≤ 101*k/100) (hm : 99*k/100 ≤ model)
    (hp : penalty ≤ k^2/100) (hn : noise ≤ k^2/100) :
    obs^2-2*model^2+penalty+noise < 0 := by
  nlinarith [sq_pos_of_pos hk]

/-- Error of changing the sign decision on one coordinate. -/
theorem signLoss (x y : ℝ) :
    |x| - x*(if y ≥ 0 then 1 else -1) ≤ 2*|x-y| := by
  rcases le_total 0 x with h|h
  · rw [abs_of_nonneg h]
    split <;> linarith [abs_nonneg (x-y), le_abs_self (x-y)]
  · rw [abs_of_nonpos h]
    split <;> linarith [abs_nonneg (x-y), neg_le_abs (x-y)]

/-- Squared determinant increment after the weak witness test.
Inputs use squared norms, so no division by a small mass is needed. -/
theorem progress (h f dot gain k : ℝ)
    (hh : 0 < h) (hf : f ≤ 2*h) (hg : 0 ≤ gain)
    (pair : k*h/4 ≤ dot) (cs : dot ≤ (h+f)*gain) :
    k ≤ 12*gain := by
  have e : k*h ≤ 12*gain*h := by nlinarith [mul_le_mul_of_nonneg_right hf hg]
  exact le_of_mul_le_mul_right e hh

/-- Aggregating signed propagation costs from (5). -/
theorem carry (norm err prev r : ℝ)
    (r1 : 1 ≤ r) (col : norm ≤ r+err) (small : err ≤ 1)
    (step : prev ≤ 2*norm+1) : prev ≤ 10*r := by linarith

#print axioms witness
#print axioms signLoss
#print axioms progress
#print axioms carry
end OneSibling
