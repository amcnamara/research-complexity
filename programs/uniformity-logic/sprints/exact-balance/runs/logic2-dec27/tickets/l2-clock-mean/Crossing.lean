import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MeanCrossing
open Finset

-- kernel r counts the fraction of tuples passing at r. On each retained
-- tuple the sum of credits is at most b. Tuple masses can be nonuniform.
theorem retainedBound (labels tuples : Finset ℕ)
    (cost : ℕ → ℕ → ℝ) (mass : ℕ → ℝ) (b : ℝ)
    (total : ∑ u ∈ tuples, mass u = 1)
    (cap : ∀ u ∈ tuples, ∑ r ∈ labels, cost r u ≤ mass u * b) :
    ∑ r ∈ labels, ∑ u ∈ tuples, cost r u ≤ b := by
  rw [sum_comm]
  apply (sum_le_sum cap).trans
  rw [← sum_mul, total, one_mul]

-- The gap alpha is compared to three losses of size alpha / 4.
theorem boundedList (labels : Finset ℕ) (kernel kept : ℕ → ℝ)
    (g lower T U alpha b : ℝ)
    (gap : T ≤ g - alpha)
    (continuity : g - alpha / 4 ≤ lower)
    (empirical : ∀ r ∈ labels, lower - alpha / 4 ≤ kernel r)
    (tail : U ≤ T + alpha / 4)
    (overflow : ∀ r ∈ labels, kernel r ≤ kept r + U)
    (cap : ∑ r ∈ labels, kept r ≤ b) :
    (labels.card : ℝ) * alpha ≤ 4 * b := by
  have charge : ∑ _r ∈ labels, alpha / 4 ≤ b := by
    apply le_trans _ cap
    exact sum_le_sum fun r hr => by linarith [empirical r hr, overflow r hr]
  rw [sum_const, nsmul_eq_mul] at charge
  linarith

-- Analytic thinning charges only the difference of detection probabilities.
theorem thinning (Ti Tw Di Dw price miss err : ℝ)
    (upper : Di ≤ Ti + price) (lower : Tw ≤ Dw + miss)
    (transfer : Dw ≤ Di + err) :
    Tw ≤ Ti + price + miss + err := by linarith

-- x can be the fitted fraction at a different table from the target.
-- z, p are target estimate and truth. e bounds each of the three errors.
theorem protectedCut (g T W s z p a D e : ℝ)
    (gap : T ≤ g-s) (cal : g ≤ W+T+e)
    (aw : |a-W| ≤ e) (productErr : |D-W*p| ≤ e) (fit : |a*z-D| ≤ e)
    (lo : 0 ≤ z) (hi : z ≤ 1) :
    (s-e)*|z-p| ≤ 3*e := by
  have low : s-e ≤ W := by linarith
  have diff := mul_le_mul_of_nonneg_right aw lo
  rw [← abs_of_nonneg lo, ← abs_mul] at diff
  have hz : |(a-W)*z| ≤ e := by
    have enn := (abs_nonneg (a-W)).trans aw
    rw [abs_of_nonneg lo] at diff
    exact diff.trans (mul_le_of_le_one_right enn hi)
  apply le_trans (mul_le_mul_of_nonneg_right low (abs_nonneg _))
  rcases le_total p z with hp | hp
  · rw [abs_of_nonneg (sub_nonneg.mpr hp)]
    linarith [(abs_le.mp hz).1, (abs_le.mp productErr).2, (abs_le.mp fit).2]
  · rw [abs_of_nonpos (sub_nonpos.mpr hp)]
    linarith [(abs_le.mp hz).2, (abs_le.mp productErr).1, (abs_le.mp fit).1]

-- Margin in the low score including measurement error. The inputs D,W
-- here are already the reported quantities. The split is on true mass w.
theorem lowScore (D W T g w s e : ℝ)
    (low : D ≤ w/3 + e) (aw : |W-w| ≤ e) (gap : T ≤ g-s+e)
    (he : 0 ≤ e) (hs : 0 ≤ s) :
    s/12 - 2*e ≤ max (W/2-D) (g-W-T) := by
  rcases le_total (s/2) w with h | h
  · apply le_trans _ (le_max_left _ _)
    linarith [(abs_le.mp aw).1]
  · apply le_trans _ (le_max_right _ _)
    linarith [(abs_le.mp aw).2]

theorem highScore (D W T g w s e : ℝ)
    (high : 2*w/3-e ≤ D) (aw : |W-w| ≤ e) (gap : T ≤ g-s)
    (cal : g ≤ w+T+e) (he : 0 ≤ e) :
    s/6-2*e ≤ D-W/2 := by
  linarith [(abs_le.mp aw).2]

#print axioms retainedBound
#print axioms boundedList
#print axioms thinning
#print axioms protectedCut
#print axioms lowScore
#print axioms highScore
end MeanCrossing
