import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace ReadoutCheck
open Finset

/-- For v(i+1) = -A v(i), the sum of (I+A) v(i) telescopes. -/
theorem residual {V : Type*} [AddCommGroup V] (A : V →+ V)
    (v : ℕ → V) (h : ∀ i, v (i+1) = -A (v i)) (n : ℕ) :
    (∑ i ∈ range n, v i) + A (∑ i ∈ range n, v i) = v 0 - v n := by
  rw [map_sum, ← sum_add_distrib]
  have eq : ∀ i, v i + A (v i) = v i - v (i+1) := by
    intro i
    rw [h i, sub_neg_eq_add]
  simp_rw [eq]
  exact sum_range_sub' v n

/-- Uniform recovery after replacing the listed input by the actual one. -/
theorem perturb (x y r u : ℝ) (hx : r < |x|) (he : |x-y| ≤ u)
    (hr : 2*u ≤ r) : r/2 < |y| := by
  have h : |x-y+y| ≤ |x-y|+|y| := abs_add_le _ _
  rw [sub_add_cancel] at h
  linarith

/-- Each local inverse column budget is bounded by d^(-2). -/
theorem price (d a b : ℝ) (hd : d = 1-a-b) (hp : 0 < d)
    (hb : 0 ≤ b) : (1+a-b)/d ≤ 1/d^2 := by
  rw [div_le_div_iff₀ hp (pow_pos hp 2)]
  have h : (1+a-b)*d ≤ 1 := by
    nlinarith [sq_nonneg (a+b), mul_nonneg hp.le hb]
  nlinarith only [mul_le_mul_of_nonneg_right h hp.le]

#print axioms residual
#print axioms perturb
#print axioms price
end ReadoutCheck
