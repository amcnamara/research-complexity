import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Physical
/-- The square-root overlap argument gives a bounded list at high TV. -/
theorem listBound (k a b : ℝ) (hk : 0 < k) (ha : 0 < a)
    (hb : b ≤ a^2/2) (gram : (k*a)^2 ≤ k+k^2*b) :
    k ≤ 2 / a^2 := by
  rw [le_div_iff₀ (by positivity : 0 < a^2)]
  apply le_of_mul_le_mul_left _ hk
  nlinarith [mul_le_mul_of_nonneg_left hb (sq_nonneg k)]

/-- Away from a resonance, a fixed loss on a fixed fraction
    gives a linear loss in the phase parameter. -/
theorem loss (p x y c h d : ℝ) (hp : c ≤ p) (hc : 0 ≤ c)
    (hy : y ≤ 1-d*h) (hu : y ≤ 1)
    (est : x ≤ p*y+(1-p)) :
    x ≤ 1-c*d*h := by
  nlinarith [mul_le_mul_of_nonneg_left hy hc,
    mul_le_mul_of_nonneg_right hp (sub_nonneg.mpr hu)]

/-- Uniform centered exponential control transfers across a
    restriction when its probability ratio is bounded. -/
theorem transfer (p q m b c : ℝ) (hp : 0 < p) (hm : 0 ≤ m)
    (h : m ≤ b) (ratio : q ≤ c*p) (hc : 0 ≤ c) :
    m*q/p ≤ b*c := by
  rw [div_le_iff₀ hp]
  nlinarith [mul_le_mul_of_nonneg_left ratio hm,
    mul_le_mul_of_nonneg_right h (mul_nonneg hc hp.le)]

#print axioms listBound
#print axioms loss
#print axioms transfer
end Physical
