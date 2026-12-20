import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace ValueBoundary
open Finset

/-- Charge fine joint success to coarse failure or to a crossed pair
of successes. Both occurrences use the same message, chosen by enc. -/
theorem nested {X M : Type} [Fintype X] [Fintype M]
    (enc : X → M) (joint neither : X → ℝ) (cross : M → X → ℝ)
    (p : ℝ) (nonneg : ∀ m x, 0 ≤ cross m x)
    (cover : ∀ x, joint x ≤ neither x + cross (enc x) x)
    (bound : ∀ m, ∑ x, cross m x ≤ p) :
    ∑ x, joint x ≤ ∑ x, neither x + (Fintype.card M : ℝ) * p := by
  classical
  calc
    _ ≤ ∑ x, (neither x + ∑ m, cross m x) := by
      refine sum_le_sum fun x _ => (cover x).trans (add_le_add (le_refl _) ?_)
      exact single_le_sum (f := fun m => cross m x)
        (fun m _ => nonneg m x) (mem_univ (enc x))
    _ ≤ _ := by
      rw [sum_add_distrib, sum_comm (s := univ) (t := univ) (f := fun x m => cross m x)]
      apply add_le_add (le_refl _)
      have h := sum_le_sum (s := univ) (fun m _ => bound m)
      simpa using h

/-- Reflect e to n-e-1. This is the ratio comparison after
clearing both positive denominators. -/
theorem reflect (e n : ℝ) (he : 0 ≤ e) (hn : 0 ≤ n) (small : 2*e+2 ≤ n) :
    n*(e+1) ≤ (n-1)*(n-e) := by
  nlinarith only [he, mul_le_mul_of_nonneg_left small hn]

/-- Absorb the reflected coarse failure term in block units. -/
theorem absorb (n J F rem : ℝ) (hn : 0 ≤ n) (budget : F ≤ J)
    (charge : n*J ≤ (n-1)*F + n*rem) : F ≤ n*rem := by
  nlinarith only [charge, mul_le_mul_of_nonneg_left budget hn]

/-- Exponent comparisons for uniform-other ternary reports. Clear
the logarithms by multiplying the inequalities by 20 and 10. -/
theorem ternary :
    (3:ℕ)^14 * 4^20 * 10^20 > 2^14 * 5^20 * 7^7 * 13^13 ∧
    (7:ℕ)^7 * 3^3 * 2^3 < 5^10 * 3^3 := by norm_num

#print axioms nested
#print axioms reflect
#print axioms absorb
#print axioms ternary
end ValueBoundary
