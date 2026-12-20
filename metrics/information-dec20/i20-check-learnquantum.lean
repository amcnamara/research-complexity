import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrefixAffinityCheck
open Finset

theorem rootRisk (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (x-y)^2*x^2 ≤ (x^2-y^2)^2 := by
  have h := mul_le_mul_of_nonneg_left (show x^2 ≤ (x+y)^2 by
    nlinarith [mul_nonneg hx hy]) (sq_nonneg (x-y))
  exact h.trans_eq (by ring)

/-- p contains expected local square-root products. -/
theorem descend {I : Type*} [Fintype I] (p child : I → ℝ) (c d : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hc : 0 ≤ c)
    (lo : 1-d ≤ ∑ i, p i) (hi : ∑ i, p i ≤ 1)
    (h : ∀ i, 1-c ≤ child i) : 1-d-c ≤ ∑ i, p i * child i := by
  have h1 := sum_le_sum (s := univ) fun i _ => mul_le_mul_of_nonneg_left (h i) (hp i)
  rw [← sum_mul] at h1
  linarith only [h1, lo, mul_le_mul_of_nonneg_right hi hc]

/-- Squared weighted ratio error after clearing the empirical denominator.
The gap is a sum of squares for arbitrary coordinates. -/
theorem angular (x y a b : ℝ) :
    (x*y*(a^2+b^2)-a*b*(x^2+y^2))^2 ≤
      (x^2+y^2)*((x-a)^2+(y-b)^2)*(a^2+b^2)^2 := by
  have h := add_nonneg (mul_nonneg (mul_nonneg (add_nonneg (sq_nonneg x) (sq_nonneg y))
      (add_nonneg (sq_nonneg a) (sq_nonneg b))) (sq_nonneg (a*(x-a)+b*(y-b))))
    (sq_nonneg ((x*b+y*a)*(x*b-y*a)))
  linarith only [h]

#print axioms rootRisk
#print axioms descend
#print axioms angular
end PrefixAffinityCheck
