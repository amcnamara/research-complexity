import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace PredictedIndices

/-- Here t is the fourth root of the posterior ratio. -/
lemma logsq {t : ℝ} (ht : 0 < t) :
    (t * Real.log t)^2 ≤ (t^2 - 1)^2 := by
  have upper := Real.log_le_sub_one_of_pos ht
  have lower := Real.log_le_sub_one_of_pos (inv_pos.mpr ht)
  rw [Real.log_inv] at lower
  have hu := mul_le_mul_of_nonneg_left upper ht.le
  have hl := mul_le_mul_of_nonneg_left lower ht.le
  rw [mul_sub, mul_inv_cancel₀ ht.ne'] at hl
  by_cases h : 1 ≤ t
  · have pos : 0 ≤ Real.log t := Real.log_nonneg h
    have hi : t * Real.log t ≤ t^2 - 1 := by linarith
    nlinarith [mul_nonneg ht.le pos]
  · have neg : Real.log t ≤ 0 := Real.log_nonpos ht.le (by linarith)
    have hi : 0 ≤ t * Real.log t - (t^2 - 1) := by nlinarith
    nlinarith [mul_nonpos_of_nonneg_of_nonpos ht.le neg]

theorem gap {p q : ℝ} (hp : 0 < p) :
    (q-p)^2 / p = 2*(p-q) + (q^2-p^2)/p := by
  field_simp
  ring

theorem tail {mean loss cov good delta : ℝ}
    (m : 0 ≤ mean) (p : 1-delta ≤ good) (c : good * mean ≤ loss+cov) :
    (1-delta)*mean ≤ loss+cov := (mul_le_mul_of_nonneg_right p m).trans c

#print axioms logsq
#print axioms gap
#print axioms tail
end PredictedIndices
