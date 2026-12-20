import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace CornerDegree

theorem point (p x : ℝ) (hp : 0 < p) (hx : 0 ≤ x) :
    x * Real.log (x / p) ≤ x * (x / p - 1) := by
  rcases hx.eq_or_lt with h|h
  · subst x
    simp
  · exact mul_le_mul_of_nonneg_left
      (Real.log_le_sub_one_of_pos (div_pos h hp)) hx

theorem edge (p q z s : ℝ) (hp : 0 < p) (hq : 0 < q)
    (ha : 0 ≤ p + z) (hb : 0 ≤ q - z) (hz : z^2 = s^2 * p * q) :
    (p + z) * Real.log ((p + z) / p) + (q - z) * Real.log ((q - z) / q)
    ≤ s^2 * (p + q) := by
  refine le_trans (add_le_add (point p _ hp ha) (point q _ hq hb)) ?_
  apply le_of_eq
  field_simp
  linear_combination (p+q) * hz

theorem splitting (a b s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : a + b ≤ s) : |a| ≤ s := by
  rw [abs_of_nonneg ha]
  linarith

#print axioms point
#print axioms edge
#print axioms splitting

end CornerDegree
