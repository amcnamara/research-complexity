import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CoarseScore
open Real Finset
variable {X : Type} [Fintype X]

/-- Restrict all sums to the positive support of the testing law.
The upper bound Z on weighted affinity may include additional cells. -/
theorem weighted (p v q w k : X → ℝ) (Z : ℝ) (pos : ∀ x, 0 < p x)
    (hw : ∀ x, 0 < w x) (hz : 0 < Z) (mass : ∑ x, p x = 1)
    (weight : ∀ x, 2 * log (w x) = 2 * k x + log (v x) + log (q x))
    (cap : ∑ x, w x ≤ Z) :
    2 * (∑ x, p x * k x) ≤ 2 * log Z +
      (∑ x, p x * (log (p x) - log (v x))) +
      (∑ x, p x * (log (p x) - log (q x))) := by
  have one (x : X) :
      2 * (p x * k x) ≤
      2 * log Z * p x + p x * (log (p x) - log (v x)) +
      p x * (log (p x) - log (q x)) + (2 * (w x / Z) - 2 * p x) := by
    have px := pos x
    have h := log_le_sub_one_of_pos (div_pos (hw x) (mul_pos hz px))
    rw [log_div (hw x).ne' (mul_pos hz px).ne',log_mul hz.ne' px.ne'] at h
    have r : w x / (Z * p x) * p x = w x / Z := by field_simp; ring
    have b := mul_le_mul_of_nonneg_right h px.le
    rw [sub_mul, sub_mul, r] at b
    linarith [congrArg (fun t : ℝ => t * p x) (weight x)]
  have h := sum_le_sum (s:=univ) fun x _ => one x
  rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum,
    ← mul_sum, mass, sum_sub_distrib, ← mul_sum, ← mul_sum, mass] at h
  simp_rw [div_eq_mul_inv, ← sum_mul, ← div_eq_mul_inv] at h
  linarith [(div_le_one hz).mpr cap]

#print axioms weighted
end CoarseScore
