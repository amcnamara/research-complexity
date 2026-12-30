import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MergedFan

/-- Two large entries in the same nonnegative rank-one factor force the
    entire corresponding rectangle to avoid the small entries of the table.
    Use b copies of a factor as the scale for the diagonal thresholds. -/
theorem rectangle (b u v x y limit eps : ℝ)
    (hb : 0 ≤ b) (hu : 0 ≤ u) (hy : 0 ≤ y)
    (hp : 1 ≤ b * (u * x)) (hq : 1 ≤ b * (v * y))
    (bound : v * x ≤ limit) (hlim : 0 ≤ limit)
    (margin : b^2 * eps * limit < 1) :
    eps < u * y := by
  by_contra! bad
  have cross := mul_le_mul_of_nonneg_left bound (mul_nonneg hu hy)
  apply (lt_irrefl (1 : ℝ))
  calc
    (1 : ℝ) = 1 * 1 := by ring
    _ ≤ b * (u * x) * (b * (v * y)) :=
      mul_le_mul hp hq zero_le_one (le_trans zero_le_one hp)
    _ = b^2 * (u * y * (v * x)) := by ring
    _ ≤ b^2 * (eps * limit) :=
      mul_le_mul_of_nonneg_left (cross.trans (mul_le_mul_of_nonneg_right bad hlim))
        (mul_nonneg hb hb |>.trans_eq (pow_two b).symm)
    _ = b^2 * eps * limit := by ring
    _ < 1 := margin

/-- The fixed edge wins with gap one when the selectors are absent,
    while its copies of the old rows retain their exact surplus. -/
theorem strictBase (L h s : ℝ) (hL : 0 ≤ L) (hs : s ≤ h) :
    L * s < L * h + 1 ∧ L * h + 1 - L * s = L * (h - s) + 1 := by
  constructor
  · linarith [mul_le_mul_of_nonneg_left hs hL]
  · ring

/-- Additional completions lose even with both selectors present. -/
theorem forbidden (B q r s t : ℝ) (hb : 0 ≤ B)
    (hq : q ≤ B) (hr : r ≤ B) (hs : s ≤ B) (ht : 1 ≤ t) :
    q + r + s - (3 * B + 1) * t < 0 := by
  linarith [mul_le_mul_of_nonneg_left ht (show 0 ≤ 3 * B + 1 by linarith)]

#print axioms rectangle
#print axioms strictBase
#print axioms forbidden

end MergedFan
