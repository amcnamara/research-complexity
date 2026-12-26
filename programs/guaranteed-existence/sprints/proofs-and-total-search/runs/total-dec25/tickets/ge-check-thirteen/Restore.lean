import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Restore an entire transcript of independent unread coins.
The weights on orders may depend on the transcript and need not be positive. -/

namespace Restore
open Finset

variable {E Ω : Type*} [Fintype Ω]

theorem restore (U : Finset E) (sign : E → Ω → ℝ) (w g : Ω → ℝ) :
    (∑ A ∈ U.powerset, ∑ x, w x * g x * ∏ e ∈ A, sign e x) / 2^U.card =
    ∑ x, w x * g x * ∏ e ∈ U, ((1 + sign e x) / 2) := by
  rw [sum_comm, sum_div]
  refine sum_congr rfl fun x _ => ?_
  rw [← mul_sum, ← prod_one_add (f := fun e => sign e x),
    prod_div_distrib, prod_const, ← mul_div_assoc]

theorem compare {R : Type*} [Fintype R] (p a b : R → ℝ) (ε : ℝ)
    (pos : ∀ r, 0 ≤ p r) (total : ∑ r, p r = 1)
    (fixed : ∑ r, p r * b r = 0)
    (diff : ∀ r, |a r - b r| ≤ ε) : |∑ r, p r * a r| ≤ ε := by
  calc
    _ = |∑ r, p r * (a r - b r)| := by
      simp_rw [mul_sub, sum_sub_distrib, fixed, sub_zero]
    _ ≤ ∑ r, |p r * (a r - b r)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ r, p r * ε := by
      refine sum_le_sum fun r _ => ?_
      rw [abs_mul, abs_of_nonneg (pos r)]
      exact mul_le_mul_of_nonneg_left (diff r) (pos r)
    _ = ε := by rw [← sum_mul, total, one_mul]

#print axioms restore
#print axioms compare

end Restore
