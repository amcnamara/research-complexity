import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace ResidualSampler

theorem envelope (h z : ℝ) :
    -(60/49)*h^2 - (12/7)*h*z =
    (3/5)*z^2 - (60/49)*(h+(7/10)*z)^2 := by ring

theorem matched (h z : ℝ) :
    -2*z^2 -(60/49)*h^2 - (12/7)*h*z =
    -2*(z+(3/7)*h)^2 - (6/7)*h^2 := by ring

theorem target (h z : ℝ) :
    -2*z^2 -(3/2)*(z+h)^2 =
    -(7/2)*(z+(3/7)*h)^2 - (6/7)*h^2 := by ring

theorem clip (w t m : ℝ) (hw : 0 ≤ w) (ht : 0 ≤ t) (ht' : t ≤ 1) (hm : 0 < m) :
    t*w - t*min w m ≤ w^2/m := by
  by_cases h : w ≤ m
  · rw [min_eq_left h, sub_self]
    exact div_nonneg (sq_nonneg w) hm.le
  rw [min_eq_right (le_of_not_ge h)]
  apply (le_div_iff₀ hm).mpr
  have hp : t*w-t*m ≤ w := by nlinarith
  exact (mul_le_mul_of_nonneg_right hp hm.le).trans
    (by nlinarith)

theorem signedGap (v : ℝ) (hl : 0 ≤ v) (hu : v ≤ 1/8) :
    5/16+v+v^3 ≤ 1/2 := by
  have hv : v^2 ≤ 1/64 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hv hl]

#print axioms envelope
#print axioms matched
#print axioms target
#print axioms clip
#print axioms signedGap
end ResidualSampler
