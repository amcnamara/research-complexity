import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedPools
open Finset

/-- For a single site the fourfold indicator difference always vanishes,
and each covariance of distinct letter differences equals -2 p_i p_j. -/
theorem site (a b c d : ℝ) :
    0 - (-2*a*b)*(-2*c*d) - (-2*a*c)*(-2*b*d) -
      (-2*a*d)*(-2*b*c) = -12*(a*b*c*d) := by ring

/-- Second moment charge for the four signed terms. -/
theorem square (a b c d : ℝ) :
    (a-b-c-d)^2 ≤ 4*(a^2+b^2+c^2+d^2) := by
  nlinarith [sq_nonneg (a+b), sq_nonneg (a+c), sq_nonneg (a+d),
             sq_nonneg (b-c), sq_nonneg (b-d), sq_nonneg (c-d)]

/-- Sum the fourth-power charges, allowing the last group to be short. -/
theorem charges {ι : Type} [Fintype ι] (sz : ι → ℝ) (L : ℝ)
    (bounds : ∀ i, 0 ≤ sz i ∧ sz i ≤ L) :
    ∑ i, (sz i)^4 ≤ (∑ i, sz i) * L^3 := by
  rw [sum_mul]
  refine sum_le_sum fun i _ => ?_
  rw [pow_succ, mul_comm]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (bounds i).1 (bounds i).2 3)
    (bounds i).1

#print axioms site
#print axioms square
#print axioms charges
end FixedPools
