import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CornerReview
open Finset

/-- Whole-vertex repair. Scores count the probability of a simultaneous
hit by one fixed overwrite, before inspecting the tested input. -/
theorem repair {ι : Type*} (s : Finset ι) (hit : ι → ℝ)
    (hne : s.Nonempty) (h : 1 ≤ 2 * ∑ i ∈ s, hit i) :
    ∃ i ∈ s, 1 ≤ 2 * (s.card : ℝ) * hit i := by
  by_contra contra
  have hlt : ∀ i ∈ s, 2 * (s.card : ℝ) * hit i < 1 := by
    intro i hi
    exact lt_of_not_ge (fun hge => contra ⟨i, hi, hge⟩)
  have hs := sum_lt_sum_of_nonempty hne hlt
  rw [← mul_sum, sum_const, nsmul_eq_mul, mul_one] at hs
  linarith [mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α := ℝ) s.card)]

/-- An unnormalized sparse mixture a lying below p has a small
nonnegative point-mass completion, regardless of the smallest atom. -/
theorem residual {ι : Type*} (s : Finset ι) (p a : ι → ℝ) (r : ℝ)
    (hp : ∑ i ∈ s, p i = 1)
    (hu : ∀ i ∈ s, a i ≤ p i)
    (hl : ∀ i ∈ s, (1-r)*p i ≤ a i) :
    (∀ i ∈ s, 0 ≤ p i - a i) ∧ ∑ i ∈ s, (p i - a i) ≤ r := by
  refine ⟨fun i hi => sub_nonneg.mpr (hu i hi), ?_⟩
  have low := sum_le_sum hl
  rw [← mul_sum, hp] at low
  rw [sum_sub_distrib, hp]
  linarith

#print axioms repair
#print axioms residual
end CornerReview
