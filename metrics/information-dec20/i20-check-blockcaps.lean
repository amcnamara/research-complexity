import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace BlockCapCheck

theorem weight (x y : ℝ) :
    |1 / (1+x^2) - 1 / (1+y^2)| ≤ |x-y| := by
  have h : |x+y| ≤ (1+x^2)*(1+y^2) := by
    apply abs_le.mpr
    constructor <;> nlinarith only [sq_nonneg (x+1/2), sq_nonneg (y+1/2),
      sq_nonneg (x-1/2), sq_nonneg (y-1/2), sq_nonneg (x*y)]
  have hx : 0 < 1+x^2 := by nlinarith [sq_nonneg x]
  have hy : 0 < 1+y^2 := by nlinarith [sq_nonneg y]
  have eq : 1 / (1+x^2) - 1 / (1+y^2) = (y-x)*(x+y) / ((1+x^2)*(1+y^2)) := by
    field_simp
    ring
  rw [eq, abs_div, abs_mul, abs_sub_comm y x, abs_of_pos (mul_pos hx hy)]
  exact (div_le_iff₀ (mul_pos hx hy)).mpr (mul_le_mul_of_nonneg_left h (abs_nonneg _))

/-- Here r is the square root of a finite subsequential entropy rate. -/
theorem rate (r a : ℝ) (ha : 0 < a) (bound : 1/2 ≤ a*r) :
    1/(4*a^2) ≤ r^2 := by
  apply (div_le_iff₀ (by nlinarith [mul_pos ha ha] : 0 < 4*a^2)).mpr
  nlinarith only [bound, sq_nonneg (a*r-1/2)]

#print axioms weight
#print axioms rate
end BlockCapCheck
