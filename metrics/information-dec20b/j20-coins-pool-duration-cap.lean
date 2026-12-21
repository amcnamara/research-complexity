import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExposureCap

/-- A discounted conditional drift bound. R is the reciprocal discount
    before the current shot and y is the conditional next expected potential. -/
theorem discount (x y c t R : ℝ) (hc : 0 ≤ c) (ht : 0 ≤ t)
    (hR : 0 < R) (h : y ≤ (1+c*t)*x) :
    y/(R*(1+(c+1)*t)) + t*x/(R*(1+(c+1)*t)) ≤ x/R := by
  have hd : 0 < R*(1+(c+1)*t) := by
    apply mul_pos hR
    linarith [mul_nonneg (show 0 ≤ c+1 by linarith) ht]
  rw [← add_div, div_le_div_iff₀ hd hR]
  nlinarith [mul_le_mul_of_nonneg_right h hR.le]

/-- After division by k times the normalized duration, the cell charge
    contains a squared duration and the finite-population mean correction. -/
theorem charge (k t n u : ℝ) :
    k*(t^2)^2*u + (k*t*n)^2 = k*t*(t^3*u+k*t*n^2) := by ring

theorem normalizes :
    (1:ℝ) + 3/2 + 2*(5/4+5/4) = 15/2 ∧
    (5:ℝ)/4 + 5/4 + 2*(1+3/2) = 15/2 := by norm_num

/-- Leading response after multiplying through by the common normalization.
    The x-only and gamma-only terms agree after summing a block. -/
theorem cancel (u v w g h : ℝ) :
    (u-g)+(v-g)+(w-h)+(w-h) = (w-g)+(w-g)+(u-h)+(v-h) := by ring

#print axioms discount
#print axioms charge
#print axioms normalizes
#print axioms cancel
end ExposureCap
