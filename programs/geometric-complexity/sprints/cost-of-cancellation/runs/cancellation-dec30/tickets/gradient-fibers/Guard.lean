import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GradientFibers

/-- The signed graph is a support function when A and B are supports,
nonnegative, and they agree for u ≥ 0. Includes both thresholds. -/
theorem guard_identity (a b u v : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (agree : 0 ≤ u → a = b) :
    max (a + b + max 0 (u - 2*b)) v = max (max (a+b) u) v := by
  congr 1
  rcases le_total u 0 with hu | hu
  · rw [max_eq_left (show u - 2*b ≤ 0 by linarith),
        max_eq_left (show u ≤ a + b by linarith), add_zero]
  · rw [agree hu]
    rcases le_total u (b+b) with h | h
    · rw [max_eq_left (show u - 2*b ≤ 0 by linarith), max_eq_left h, add_zero]
    · rw [max_eq_right (show 0 ≤ u - 2*b by linarith), max_eq_right h]
      ring

/-- Determinant of consecutive gap slopes. The two rows belong to
different copies, staggered by one height on the winning side. -/
theorem consecutive (x y d e bit : ℝ) (hx : x ≠ 0) (h : d ≠ e) :
    x * (y - 2*bit*(y+d) + e) - (y+d)*(x - 2*bit*x) ≠ 0 := by
  have hdet : x * (y - 2*bit*(y+d) + e) - (y+d)*(x - 2*bit*x)
      = x * (e-d) := by ring
  rw [hdet]
  exact mul_ne_zero hx (sub_ne_zero.mpr h.symm)

#print axioms guard_identity
#print axioms consecutive
end GradientFibers
