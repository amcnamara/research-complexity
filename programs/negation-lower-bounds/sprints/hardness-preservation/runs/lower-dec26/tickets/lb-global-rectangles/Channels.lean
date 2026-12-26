import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace HallChannels

-- The two means are normalized to 1. A and B are variances of square
-- roots, x and y standard deviations of the original functions.
theorem reverse (A B x y cov : ℝ) (a : 0 ≤ A) (b : 0 ≤ B)
    (a' : A ≤ 1) (b' : B ≤ 1)
    (f : x^2 ≤ 8*A) (g : y^2 ≤ 8*B) (c : -x*y ≤ cov) :
    (1-A)*(1-B) ≤ 1 + cov/8 := by
  nlinarith [sq_nonneg (x-y), mul_nonneg a (sub_nonneg.mpr b'),
    mul_nonneg b (sub_nonneg.mpr a')]

-- Squared L2 norm against fourth moments after dividing out smoothing.
theorem fourth (m s : ℝ) :
    m^4 + 6*m^2*s^2/36 + 8*m*s^3/27 + 16*s^4/81 ≤ (m^2+s^2)^2 := by
  nlinarith [sq_nonneg (m*s-s^2), sq_nonneg (m*s), sq_nonneg (s^2)]

-- Truncated third power, expanded at x through order two.
theorem cubic (x y : ℝ) :
    |(max 0 (x+y))^3 - ((max 0 x)^3 + 3*(max 0 x)^2*y + 3*(max 0 x)*y^2)| ≤
      |y|^3 := by
  by_cases a : 0 ≤ x
  · rw [max_eq_right a]
    have eq : x^3 + 3*x^2*y + 3*x*y^2 = (x+y)^3 - y^3 := by ring
    rw [eq]
    by_cases b : 0 ≤ x+y
    · rw [max_eq_right b, sub_sub_cancel, abs_pow]
    · have c : x+y ≤ 0 := le_of_not_ge b
      have d : y ≤ 0 := by linarith
      have h : y^3 ≤ (x+y)^3 := by
        nlinarith [mul_nonneg a (sq_nonneg (x+y)),
          mul_nonneg a (mul_nonneg_of_nonpos_of_nonpos c d),
          mul_nonneg a (sq_nonneg y)]
      rw [max_eq_left c, abs_of_nonpos d]
      have z : (x+y)^3 ≤ 0 := by nlinarith [mul_nonpos_of_nonpos_of_nonneg c (sq_nonneg (x+y))]
      rw [abs_le]
      constructor <;> nlinarith
  · have b : x ≤ 0 := le_of_not_ge a
    rw [max_eq_left b]
    have h : max 0 (x+y) ≤ |y| := max_le (abs_nonneg _) (by linarith [le_abs_self y])
    simp only [zero_pow (by decide : 3 ≠ 0), zero_pow (by decide : 2 ≠ 0),
      mul_zero, zero_mul, add_zero, sub_zero, abs_pow, abs_of_nonneg (le_max_left (0:ℝ) (x+y))]
    exact pow_le_pow_left₀ (le_max_left _ _) h 3

#print axioms reverse
#print axioms fourth
#print axioms cubic
end HallChannels
