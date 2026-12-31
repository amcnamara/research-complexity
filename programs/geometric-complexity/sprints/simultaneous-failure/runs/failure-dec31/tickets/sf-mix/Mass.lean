import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace FailureMix
open Finset
noncomputable section

/-- The price contrast is divided by N², the paid mass by N.
    The first hypothesis is the componentwise projection estimate for
    the covered terms. The second and third are its two budgets. -/
theorem contrast {I : Type} [Fintype I]
    (p a m : I → ℝ) (v total : ℝ)
    (h : ∀ i, p i ≤ v * a i + m i / 32)
    (ha : v * ∑ i, a i ≤ 1 / 8) (hm : ∑ i, m i ≤ 2)
    (ht : 3 / 4 ≤ total) : 1 / 2 ≤ total - ∑ i, p i := by
  have hsum : (∑ i, p i) ≤ ∑ i, (v * a i + m i / 32) :=
    sum_le_sum fun i _ => h i
  simp only [sum_add_distrib, ← mul_sum, div_eq_mul_inv, ← sum_mul] at hsum
  linarith

/-- y is the uncovered payment divided by N, including the weight of
    each sign word. z is the corresponding centered quadratic divided
    by N. Completing a square implements the weighted moment estimate. -/
theorem mass {S : Type} [Fintype S] (y z : S → ℝ) (hy : ∀ s, 0 ≤ y s)
    (hc : 1 / 2 ≤ ∑ s, y s * z s) (hh : ∑ s, y s * z s ^ 2 ≤ 16) :
    1 / 64 ≤ ∑ s, y s := by
  have hsq : 0 ≤ ∑ s, ((y s * z s ^ 2 - 64 * (y s * z s)) + 1024 * y s) := by
    apply sum_nonneg
    intro s _
    rw [show (y s * z s ^ 2 - 64 * (y s * z s)) + 1024 * y s =
       y s * (z s - 32) ^ 2 by ring]
    exact mul_nonneg (hy s) (sq_nonneg _)
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum] at hsq
  linarith

#print axioms contrast
#print axioms mass
end
end FailureMix
