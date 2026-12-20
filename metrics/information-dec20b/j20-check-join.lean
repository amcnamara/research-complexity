import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace JoinReview
open Finset

/-- x,y are sibling acceptance weights. The denominator w is the
product of global retained mass and the conditional retained mass. -/
theorem covered (x y w : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ux : x ≤ 1) (uy : y ≤ 1) (hw : 0 < w) (uw : w ≤ 1) :
    x*y ≤ min 1 (x*y/w) := by
  apply le_min
  · nlinarith [mul_le_mul_of_nonneg_right ux hy]
  apply (le_div_iff₀ hw).mpr
  exact mul_le_of_le_one_right (mul_nonneg hx hy) uw

theorem integrated {ι : Type*} (s : Finset ι) (p a overlap : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i)
    (mass : ∑ i ∈ s, p i = 1)
    (fibre : ∀ i ∈ s, a i ^ 2 ≤ overlap i) :
    (∑ i ∈ s, p i*a i)^2 ≤ ∑ i ∈ s, p i*overlap i := by
  let m := ∑ i ∈ s, p i*a i
  have h : ∑ i ∈ s, (2*m*(p i*a i)-m^2*p i) ≤ ∑ i ∈ s, p i*overlap i := by
    apply sum_le_sum
    intro i hi
    nlinarith [mul_nonneg (hp i hi) (sq_nonneg (a i - m)),
      mul_le_mul_of_nonneg_left (fibre i hi) (hp i hi)]
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, mass] at h
  change 2*m*m-m^2*1 ≤ _ at h
  change m^2 ≤ _
  nlinarith

#print axioms covered
#print axioms integrated
end JoinReview
