import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SuffixReview
open Finset

/-- The two label mass functions are restricted to one prefix. They need
not have equal mass. z gives the true joint mass on the next letters
and next labels at this prefix. -/
theorem deploy {S C : Type*} [Fintype S] [Fintype C]
    (A : S → C → ℝ) (p g : S → ℝ) (z : C → ℝ)
    (h : ∀ i j, 0 ≤ A i j) (norm : ∀ i, ∑ j, A i j = 1) :
    ∑ j, |(∑ i, g i * A i j) - z j| ≤
    (∑ i, |g i - p i|) + ∑ j, |(∑ i, p i * A i j) - z j| := by
  have row (j : C) : |(∑ i, g i * A i j) - z j| ≤
      (∑ i, |g i - p i| * A i j) + |(∑ i, p i * A i j) - z j| := by
    apply le_trans (abs_sub_le _ (∑ i, p i * A i j) _)
    apply add_le_add_right
    rw [← sum_sub_distrib]
    apply le_trans (abs_sum_le_sum_abs _ _)
    apply sum_le_sum
    intro i _
    rw [← sub_mul, abs_mul, abs_of_nonneg (h i j)]
  have total := sum_le_sum (s := univ) (fun j _ => row j)
  rw [sum_add_distrib, sum_comm (f := fun j i => |g i - p i| * A i j)] at total
  simp_rw [← mul_sum, norm, mul_one] at total
  exact total

/-- Two estimated row substitutions, the empirical partition bound
and the grid generalization error. -/
theorem robust (d t a train eval loss : ℝ)
    (hd : d ≤ 2*a + 2*t) (hm : train ≤ 2*(5*(4*d+2*t)+t))
    (he : eval ≤ train + 2*t) (hg : loss ≤ eval + 3*t) :
    loss ≤ 80*a + 107*t := by linarith

#print axioms deploy
#print axioms robust
end SuffixReview
