import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace StreamCheck
open Finset

/-- At one successor, average the new vertex mass and the indicator
    for a chosen originating state with independent splitting coins.
    The unnormalized identities include zero-probability successors. -/
theorem ancestor {I J : Type*} [Fintype I] [Fintype J]
    (v : I → ℝ) (a : J → ℝ) (p w u : ℝ)
    (hv : p * ∑ i, v i = w)
    (ha : w * ∑ j, a j = u) :
    (∑ i, ∑ j, p * v i * a j) = u := by
  simp only [← mul_sum, ← sum_mul, hv, ha]

/-- Turn endpoint mass transfer into a positive retained fraction. -/
theorem useful (good missing c : ℝ)
    (hg : 1/16 - c ≤ good) (hm : missing ≤ 1/100 + c)
    (hc : c ≤ 1/100) : 1/50 < good - missing := by
  linarith

/-- Total variation of the two executions from the per-vertex errors.
    Coupled losses are summed with no independence assumption. -/
theorem path {I : Type*} [Fintype I] (b : ℝ) (loss : I → ℝ)
    (hb : 0 < b) (hn : (Fintype.card I : ℝ) = b)
    (h : ∀ i, loss i * b^4 ≤ 1) :
    (∑ i, loss i) * b^3 ≤ 1 := by
  have hh := sum_le_sum (s := univ) (fun i _ => h i)
  rw [← sum_mul, sum_const, card_univ, nsmul_eq_mul, hn, mul_one] at hh
  apply le_of_mul_le_mul_right _ hb
  rw [mul_assoc, ← pow_succ, one_mul]
  exact hh

#print axioms ancestor
#print axioms useful
#print axioms path
end StreamCheck
