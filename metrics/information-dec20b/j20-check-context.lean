import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace ContextReview

/-- The credible prefixes need only an upper threshold for d.
The clipped estimate supplies the residual norm e in the empirical measure. -/
theorem light {ι : Type*} (s : Finset ι) (h d e : ι → ℝ) (r : ℝ)
    (h0 : ∀ i ∈ s, 0 ≤ h i) (d0 : ∀ i ∈ s, 0 ≤ d i)
    (cap : ∀ i ∈ s, d i ≤ r) :
    ∑ i ∈ s, h i * (d i * e i)^2 ≤
      r * ∑ i ∈ s, h i * d i * (e i)^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  have t := mul_le_mul_of_nonneg_right (cap i hi)
    (mul_nonneg (mul_nonneg (h0 i hi) (d0 i hi)) (sq_nonneg (e i)))
  linarith

/-- The heavy part stays separate. A quarter budget on the
remaining transferred norm squared suffices in this proof. -/
theorem combine (heavy clip proj b : ℝ) (hp : heavy ≤ b)
    (hc : clip^2 ≤ b) (ht : 4*proj^2 ≤ b) :
    heavy + (clip+proj)^2 ≤ 4*b := by
  linarith [sq_nonneg (clip-proj), sq_nonneg proj]

/-- A signed candidate needs the comparison event and its complement.
Inputs are discrepancies of the selected table from P on these events
and the corresponding discrepancies of the good candidate. -/
theorem signed (x y u v t : ℝ) (hx : |x| ≤ 3*t) (hy : |y| ≤ 3*t)
    (hu : |u| ≤ t) (hv : |v| ≤ t) :
    |x-u| + |y-v| ≤ 8*t := by
  linarith [abs_sub x u, abs_sub y v]

#print axioms light
#print axioms combine
#print axioms signed
end ContextReview
