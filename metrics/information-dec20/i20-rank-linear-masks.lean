import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RankMasks

/-- Interval of rates with prescribed number of arrivals by a
specified last arrival. The second clock may have zero rate. -/
theorem race (l h t u v : ℝ) (ht : 0 < t) (hv : 0 < v) :
    (l ≤ t/v*u ∧ t/v*u < h) ↔
    (l/t ≤ u/v ∧ u/v < h/t) := by
  have a : t/v*u = u/v*t := by field_simp; ring
  rw [a, div_le_iff₀ ht, lt_div_iff₀ ht]

/-- Relative error on the common good set gives a linear
factor multiplying the pointwise absolute probability error. -/
theorem good (x y A : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (ha : 0 ≤ A)
    (small : |x^2-y^2| ≤ A*(x^2+y^2)) :
    (x-y)^2 ≤ A*|x^2-y^2| := by
  by_cases zero : x+y = 0
  · have : x = y := by linarith
    rw [this, sub_self, sub_self, abs_zero, mul_zero]
    norm_num
  have pos : 0 < (x+y)^2 := sq_pos_of_ne_zero zero
  apply le_of_mul_le_mul_right _ pos
  have inc : |x^2-y^2| ≤ A*(x+y)^2 := by
    apply small.trans
    exact mul_le_mul_of_nonneg_left (by nlinarith [mul_nonneg hx hy]) ha
  calc
    _ = |x^2-y^2| * |x^2-y^2| := by rw [abs_mul_abs_self]; ring
    _ ≤ |x^2-y^2| * (A*(x+y)^2) := mul_le_mul_of_nonneg_left inc (abs_nonneg _)
    _ = _ := by ring

#print axioms race
#print axioms good
end RankMasks
