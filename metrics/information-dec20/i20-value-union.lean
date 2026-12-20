import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace ValueUnion
open Finset

/-- A selected flag pattern is charged against each served target
marginal individually. The atom weights here include the input. -/
theorem patternBound {I : Type} [Fintype I] (p chosen : I → ℝ)
    (keep target : ℝ)
    (cut : ∀ i, chosen i ≤ p i * keep)
    (cal : (∑ i, p i) * keep ≤ target) :
    ∑ i, chosen i ≤ target := by
  have total := sum_le_sum (s := univ) fun i _ => cut i
  rw [← sum_mul] at total
  exact total.trans cal

/-- Conditional mass in the four validity patterns. -/
theorem validity (none first second both single joint : ℝ)
    (mass : none + first + second + both = 1)
    (nn : 0 ≤ none) (ha : first + both ≤ single)
    (hb : second + both ≤ single) (hab : both ≤ joint) :
    first + both + (second + both) ≤ min (2 * single) (1 + joint) := by
  exact le_min (by linarith) (by linarith)

/-- Clear logarithms in the two strict binary-divergence comparisons. -/
theorem tails :
    (7:ℕ)^7 * 13^13 > 2 * 10^20 ∧
    (6^3 * 4^2 : ℕ)^5 < 2 * (5^5)^5 := by norm_num

#print axioms patternBound
#print axioms validity
#print axioms tails
end ValueUnion
