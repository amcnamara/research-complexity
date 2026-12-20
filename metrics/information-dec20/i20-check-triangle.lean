import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TriangleReview
open Finset
variable {I Ω : Type*} [Fintype I] [Fintype Ω]

/-- Twice the mixed coefficient in the unnormalized symmetric score.
The pure score sums vanish for unbiased signs and for responses with
disjoint neighborhoods on each edge. No off-edge condition is needed. -/
theorem gain (K : I → I → ℝ) (z s : Ω → I → ℝ)
    (symm : ∀ i j, K i j = K j i)
    (pure : ∀ i j, K i j ≠ 0 →
      ∑ w, (z w i * z w j + s w i * s w j) = 0)
    (response : ∀ w i, s w i * (∑ j, K i j * z w j) = |∑ j, K i j * z w j|) :
    (∑ i, ∑ j, ∑ w, K i j * (z w i + s w i) * (z w j + s w j)) =
    2 * ∑ i, ∑ w, |∑ j, K i j * z w j| := by
  let M (i j : I) := ∑ w, s w i * (K i j * z w j)
  have pair (i j : I) :
      (∑ w, K i j * (z w i + s w i) * (z w j + s w j)) = M i j + M j i := by
    have zero : K i j * (∑ w, (z w i * z w j + s w i * s w j)) = 0 := by
      by_cases h : K i j = 0
      · rw [h, zero_mul]
      · rw [pure i j h, mul_zero]
    conv_rhs => rw [← zero_add (M i j + M j i), ← zero]
    unfold M
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro w _
    rw [symm j i]
    ring
  have row (i : I) : (∑ j, M i j) = ∑ w, |∑ j, K i j * z w j| := by
    unfold M
    rw [sum_comm]
    apply sum_congr rfl
    intro w _
    rw [← mul_sum, response]
  simp_rw [pair, sum_add_distrib]
  rw [sum_comm (f := fun i j => M j i), two_mul]
  simp_rw [row]

#print axioms gain
end TriangleReview
