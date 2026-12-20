import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace CappedGraph

/-- Testing the two signs on the positive 2x2 block bounds the
extra diagonal price needed after selecting the larger diagonal. -/
theorem bump (x y j w : ℝ)
    (hplus : 0 ≤ x + y + 2*(j+w)) (hminus : 0 ≤ x + y - 2*(j+w)) :
    max 0 (|j| - max x y) ≤ |w| := by
  refine max_le (abs_nonneg w) (sub_le_iff_le_add.mpr ?_)
  apply abs_le.mpr
  constructor
  · linarith [le_max_left x y, le_max_right x y, le_abs_self w]
  · linarith [le_max_left x y, le_max_right x y, neg_le_abs w]

/-- Normalize only after restoring both diagonal lower bounds.
No restriction on how fast the cap a goes to zero. -/
theorem normalize (x y j a v : ℝ)
    (hj : 0 < j) (hx : j ≤ x) (hy : j ≤ y) (hv : |v| ≤ a) :
    |v| / Real.sqrt (x*y) ≤ a / j := by
  have hxy : j ≤ Real.sqrt (x*y) := by
    have h : j*j ≤ x*y :=
      mul_le_mul hx hy hj.le (le_trans hj.le hx)
    simpa [Real.sqrt_sq hj.le, ← pow_two] using Real.sqrt_le_sqrt h
  exact div_le_div₀ (le_trans (abs_nonneg _) hv) hv hj hxy

#print axioms bump
#print axioms normalize
end CappedGraph
