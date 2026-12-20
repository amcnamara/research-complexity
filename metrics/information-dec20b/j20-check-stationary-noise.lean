import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StationaryCheck
open Finset

/-- A linear functional witnessing distance at most e in its dual scale
cannot strictly separate an interior center from every net point. -/
theorem supportNet (center top net dual e : ℝ) (hd : 0 ≤ dual) (he : 0 ≤ e)
    (hball : center + e * dual ≤ top) (hnet : top - net ≤ e * dual / 2) :
    center ≤ net := by
  nlinarith [mul_nonneg hd he]

/-- Difference of two adjacent Cesàro averages, one coordinate. -/
theorem initialShift (v : ℕ → ℝ) (n : ℕ) :
    (∑ j ∈ range n, v (j+1)) - (∑ j ∈ range n, v j) = v n - v 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ]
    linarith

/-- The signed submatrix on adjacent single-coordinate tests has
negative determinant, independent of the real part of the eigenvalue. -/
theorem lagMinor (a b d : ℝ) (hb : 0 < b) (hd : 0 < d) :
    d * (d * (a^2-b^2)) - (d*a)^2 < 0 := by
  have h : 0 < (d*b)^2 := sq_pos_of_pos (mul_pos hd hb)
  linarith only [h]

#print axioms supportNet
#print axioms initialShift
#print axioms lagMinor
end StationaryCheck
