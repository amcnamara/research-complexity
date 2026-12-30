import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace OutsideLengths

/-- The exposed graph of a binary product. -/
theorem penalty (x y z : ℝ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (hz : z = 0 ∨ z = 1) :
    0 ≤ x * y - 2 * x * z - 2 * y * z + 3 * z ∧
    (x * y - 2 * x * z - 2 * y * z + 3 * z = 0 ↔ z = x * y) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hz with rfl | rfl <;> norm_num

/-- A rank-one term large on two disjoint entries excludes even a shifted
singleton intersection on one cross. Here q is m squared. -/
theorem valid (b q x y z w : ℝ) (hb : 0 < b) (hq : 1 ≤ q)
    (hx : 1 / b ≤ x) (hy : 1 / b ≤ y) (hz : z ≤ 1 / (4*b^2*q))
    (hw : w ≤ q+1) (hw0 : 0 ≤ w) (hrank : x*y = z*w) : False := by
  have hp : 0 < q := by linarith
  have hu : 0 < 1 / (4*b^2*q) := by positivity
  have ht : 1 / (4*b^2*q) * (q+1) < 1 / b * (1 / b) := by
    calc
      _ < 1 / (4*b^2*q) * (4*q) := mul_lt_mul_of_pos_left (by linarith) hu
      _ = _ := by field_simp; ring
  have low := mul_le_mul hx hy (by positivity) (le_trans (by positivity) hx)
  have high := mul_le_mul hz hw hw0 hu.le
  exact (not_lt_of_ge (low.trans (hrank.le.trans high))) ht

/-- Empty rows are omitted. -/
theorem count (b m : ℕ) (large : (b+1)*2^m < 3^m)
    (cover : 3^m - 2^m ≤ b*2^m) : False := by
  rw [add_mul, one_mul] at large
  omega

/-- Sum the per-face absolute changes after realizing each requested
direction by a difference of two points at scale r. -/
theorem loss (p s r e : ℝ) (hr : 0 < r)
    (hp : p*r ≤ 2*s) (hs : s ≤ e*r/2) : p ≤ e := by
  apply le_of_mul_le_mul_right _ hr
  linarith

#print axioms penalty
#print axioms valid
#print axioms count
#print axioms loss
end OutsideLengths
