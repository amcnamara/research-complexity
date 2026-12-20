import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PairPinReview
open Finset

/-- At a fixed record the mean change upon learning the true sampled state
equals the posterior distance from a product, even when some rows are null. -/
theorem refineCost {I J : Type*} [Fintype I] [Fintype J]
    (p : I → ℝ) (r : J → ℝ) (joint cond : I → J → ℝ)
    (hp : ∀ i, 0 ≤ p i)
    (dis : ∀ i j, joint i j = p i * cond i j) :
    ∑ i, p i * (∑ j, |cond i j - r j|) =
      ∑ i, ∑ j, |joint i j - p i * r j| := by
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum]
  refine sum_congr rfl fun j _ => ?_
  rw [dis, ← mul_sub, abs_mul, abs_of_nonneg (hp i)]

#print axioms refineCost
end PairPinReview
