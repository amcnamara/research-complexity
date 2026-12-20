import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Lower-bound the information in an always valid pair by the
collision mass of its product marginals. Uses natural logarithms. -/
namespace TiltReview
open Finset Real
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem collision (p q : ι → ι → ℝ)
    (hp : ∀ i j, 0 ≤ p i j) (hq : ∀ i j, 0 ≤ q i j)
    (ac : ∀ i j, 0 < p i j → 0 < q i j)
    (valid : ∀ i, p i i = 0)
    (massp : ∑ i, ∑ j, p i j = 1) (massq : ∑ i, ∑ j, q i j = 1) :
    ∑ i, q i i ≤ ∑ i, ∑ j, p i j * (log (p i j) - log (q i j)) := by
  have step (i j : ι) :
      p i j - q i j + (if i = j then q i j else 0) ≤
      p i j * (log (p i j) - log (q i j)) := by
    by_cases h : i = j
    · subst j
      simp [valid]
    rw [if_neg h, add_zero]
    rcases (hp i j).eq_or_lt with h0 | h0
    · rw [← h0, zero_mul]
      linarith [hq i j]
    have a := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos (ac i j h0) h0)) h0.le
    rw [log_div (ac i j h0).ne' h0.ne', mul_sub (p i j) (_ / p i j),
        mul_div_cancel₀ _ h0.ne'] at a
    linarith only [a]
  have h := sum_le_sum (s := univ) fun i _ =>
    sum_le_sum (s := univ) fun j _ => step i j
  simp only [sum_add_distrib, sum_sub_distrib, sum_ite_eq, mem_univ, if_true,
    massp, massq, sub_self, zero_add] at h
  exact h

#print axioms TiltReview.collision
end TiltReview
