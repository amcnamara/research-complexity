import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueBox
open Finset

/-- Conditioning on every other input coordinate leaves a score
between b and b+A. Its mean increment is p*A. The aligned Bernoulli
increment maximizes the expected positive part at threshold zero. -/
theorem align {U : Type} [Fintype U] (b A p : ℝ) (w z : U → ℝ)
    (pos : 0 < A) (hw : ∀ u, 0 ≤ w u)
    (norm : ∑ u, w u = 1) (lo : ∀ u, 0 ≤ z u) (hi : ∀ u, z u ≤ A)
    (mean : ∑ u, w u * z u = p * A) :
    ∑ u, w u * max (b + z u) 0 ≤
      (1-p) * max b 0 + p * max (b+A) 0 := by
  have chord (u : U) :
      A * max (b + z u) 0 ≤
      (A - z u) * max b 0 + z u * max (b+A) 0 := by
    have h1 := sub_nonneg.mpr (hi u)
    rcases le_total 0 (b + z u) with h | h
    · rw [max_eq_left h]
      nlinarith only [
        mul_le_mul_of_nonneg_left (le_max_left b 0) h1,
        mul_le_mul_of_nonneg_left (le_max_left (b+A) 0) (lo u)]
    · rw [max_eq_right h, mul_zero]
      exact add_nonneg (mul_nonneg h1 (le_max_right _ _))
        (mul_nonneg (lo u) (le_max_right _ _))
  have point (u : U) :
      A * (w u * max (b + z u) 0) ≤
      (w u * A - w u * z u) * max b 0 + w u * z u * max (b+A) 0 := by
    nlinarith only [mul_le_mul_of_nonneg_left (chord u) (hw u)]
  have total := sum_le_sum (s := univ) fun u _ => point u
  rw [← mul_sum, sum_add_distrib, ← sum_mul, ← sum_mul, sum_sub_distrib,
    ← sum_mul, norm, mean] at total
  apply le_of_mul_le_mul_left _ pos
  linarith only [total]

#print axioms align
end ValueBox
