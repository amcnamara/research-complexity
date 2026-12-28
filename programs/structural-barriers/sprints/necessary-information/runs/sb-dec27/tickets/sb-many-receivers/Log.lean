import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Implications used in the averaged spanning comparison. -/
namespace ManyReceivers
open Real Finset

/-- On a large deviation the higher-rank square or the fourth power of the
one-direction sum pays for the squared fluctuation, after clearing the cutoff. -/
theorem tail (h w e : ℝ) (large : e^2 ≤ (h-w)^2) :
    e^2 * (h-w)^2 ≤ 4 * e^2 * h^2 + 16 * w^4 := by
  by_cases small : (h-w)^2 ≤ 4*h^2
  · nlinarith only [mul_le_mul_of_nonneg_left small (sq_nonneg e), sq_nonneg (w^2)]
  · have ww : (h-w)^2 ≤ 4*w^2 := by
      nlinarith [sq_nonneg (h+w)]
    have z := mul_le_mul (large.trans ww) ww (sq_nonneg (h-w))
      (show 0 ≤ 4*w^2 by positivity)
    nlinarith only [z, sq_nonneg (e*h)]

/-- Cauchy's quadratic bound on the support convolution for three directions. -/
theorem triangle {A : Type} [Fintype A] (z : A → ℝ) (p : A ≃ A) :
    ∑ i, |z i * z (p i)| ≤ ∑ i, (z i)^2 := by
  calc
    _ ≤ ∑ i, ((z i)^2 + (z (p i))^2) / 2 := by
      apply sum_le_sum
      intro i _
      rw [abs_mul]
      nlinarith [sq_nonneg (|z i| - |z (p i)|), sq_abs (z i), sq_abs (z (p i))]
    _ = _ := by
      simp only [div_eq_mul_inv]
      rw [← sum_mul, sum_add_distrib, Equiv.sum_comp p (fun i ↦ (z i)^2)]
      ring

/-- For a density on the full-rank support, any number of positive scores
can be combined without a loss depending on their count. -/
theorem aggregate {X J : Type} [Fintype X] [Fintype J]
    (q : X → ℝ) (p : J → X → ℝ) (gain : J → ℝ)
    (mass : (∑ x, q x) = 1) (nonneg : ∀ x, 0 ≤ q x)
    (pos : ∀ j x, 0 < p j x)
    (lower : ∀ j, gain j ≤ ∑ x, q x * log (p j x)) :
    1 + (∑ j, gain j) ≤ ∑ x, q x * ∏ j, p j x := by
  have aux (x : X) : q x + (∑ j, q x * log (p j x)) ≤ q x * ∏ j, p j x := by
    have h := log_le_sub_one_of_pos
      (prod_pos (s := univ) (f := fun j ↦ p j x) fun j _ ↦ pos j x)
    rw [log_prod univ (fun j ↦ p j x) (fun j _ ↦ (pos j x).ne')] at h
    rw [← mul_sum]
    linarith [mul_le_mul_of_nonneg_left h (nonneg x)]
  have a := sum_le_sum (s := univ) fun x _ ↦ aux x
  rw [sum_add_distrib, mass, sum_comm] at a
  exact le_trans (add_le_add_left (sum_le_sum fun j _ ↦ lower j) 1) a

#print axioms tail
#print axioms triangle
#print axioms aggregate
end ManyReceivers
