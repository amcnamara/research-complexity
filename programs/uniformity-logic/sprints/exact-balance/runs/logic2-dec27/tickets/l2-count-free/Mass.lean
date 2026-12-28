import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/- The variables below are unnormalised finite masses. The two hypotheses
   on the functions in cornerPositive come from the diagonal terms after
   reindexing at an observed root, and at an observed X root. -/
namespace LocalCorner
open Finset

variable {ι α : Type} [Fintype ι] [Fintype α]

theorem cornerPositive (m x : ι → ℝ) (y a : ℝ)
    (mass : 0 < ∑ i, m i)
    (tied : ∀ i, m i ≤ y)
    (signs : y = ∑ i, x i)
    (first : ∀ i, x i ≤ a) : 0 < a := by
  by_contra! ha
  have hy : y ≤ 0 := by
    rw [signs]
    exact sum_nonpos (fun i _ => le_trans (first i) ha)
  exact (not_le.mpr mass) (sum_nonpos (fun i _ => le_trans (tied i) hy))

/-- Negative coefficients here are intentional. Both sums are taken on the
    common finer query set, including any extra comparisons with i. -/
theorem residualMarginal (p : α → ℝ) (q : α → ι → ℝ) (u : ℝ) (v : ι → ℝ)
    (ordinary : ∑ j, p j = u)
    (joint : ∀ i, ∑ j, q j i = v i) :
    ∑ j, (p j - ∑ i, q j i) = u - ∑ i, v i := by
  rw [sum_sub_distrib, ordinary, sum_comm (f := q)]
  simp_rw [joint]

/-- Under a split law, the residual at a corner event is zero:
    the diagonal consumes its entire mass. -/
theorem cornerResidual [DecidableEq ι] (z : ι) (p : ℝ) (q : ι → ℝ)
    (diag : q z = p) (apart : ∀ i, i ≠ z → q i = 0) :
    p - ∑ i, q i = 0 := by
  rw [sum_eq_single z, diag, sub_self]
  · exact fun i _ hi => apart i hi
  · simp

/-- A nonnegative residual whose corner mass vanishes must vanish
    already at the empty observation. -/
theorem exhaust (m x : ι → ℝ) (y c b r : ℝ)
    (gap : 0 < b) (scale : 0 < c) (nr : 0 ≤ r)
    (incidence : c * (∑ i, m i) = b * r)
    (tied : ∀ i, m i ≤ y) (signs : y = ∑ i, x i)
    (first : ∀ i, x i ≤ 0) : r = 0 := by
  by_contra ne
  have pr := lt_of_le_of_ne nr (Ne.symm ne)
  have mm : 0 < ∑ i, m i := by
    have h := mul_pos gap pr
    rw [← incidence] at h
    exact pos_of_mul_pos_right h scale.le
  exact lt_irrefl 0 (cornerPositive m x y 0 mm tied signs first)

/-- Retaining a corner gives unit conditional corner count. If a
    return exhibits r exhaustive classes, the side must equal r. -/
theorem winding (r s w : ℝ)
    (pos : 0 < s) (small : 0 ≤ r) (first : w = r * 1)
    (roots : s ^ 2 = r * w) : r = s := by
  rw [mul_one] at first
  rw [first, sq] at roots
  rcases lt_trichotomy r s with h|h|h
  · nlinarith [mul_pos (sub_pos.mpr h) (add_pos_of_pos_of_nonneg pos small)]
  · exact h
  · nlinarith [mul_pos (sub_pos.mpr h) (add_pos_of_pos_of_nonneg pos small)]

end LocalCorner

#print axioms LocalCorner.cornerPositive
#print axioms LocalCorner.residualMarginal
#print axioms LocalCorner.cornerResidual
#print axioms LocalCorner.exhaust
#print axioms LocalCorner.winding
