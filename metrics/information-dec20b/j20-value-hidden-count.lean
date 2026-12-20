import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenCount
open Finset
variable {I : Type*} [Fintype I] [DecidableEq I]

/-- Pairwise correlation controls the second moment at any nonnegative
distribution over columns. The diagonal bound need not be one. -/
theorem gram (w : I → ℝ) (g : I → I → ℝ) (d a : ℝ)
    (hn : ∑ i, w i = 1) (hp : ∀ i, 0 ≤ w i) (ha : 0 ≤ a)
    (hd : ∀ i, g i i ≤ d) (ho : ∀ i j, i ≠ j → g i j ≤ a) :
    ∑ i, ∑ j, w i * w j * g i j ≤ a + d * ∑ i, (w i)^2 := by
  calc
    _ ≤ ∑ i, ∑ j, (w i * w j * a + if i = j then d * (w i)^2 else 0) := by
      refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
      by_cases h : i = j
      · subst j
        rw [if_pos rfl]
        have hi := mul_le_mul_of_nonneg_left (hd i) (mul_nonneg (hp i) (hp i))
        nlinarith [mul_nonneg (mul_nonneg (hp i) (hp i)) ha]
      · rw [if_neg h, add_zero]
        exact mul_le_mul_of_nonneg_left (ho i j h) (mul_nonneg (hp i) (hp j))
    _ = _ := by
      simp_rw [sum_add_distrib, ← sum_mul, ← mul_sum, hn]
      simp [hn, ← mul_sum]

/-- The comparison set tournament with empirical count histograms. -/
theorem tournament (a b c e : ℝ) (hab : |a-b| ≤ 2*e) (hbc : |b-c| ≤ e) :
    |a-c| ≤ 3*e := by
  rw [abs_le] at *
  constructor <;> linarith

#print axioms gram
#print axioms tournament
end HiddenCount
