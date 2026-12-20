import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace SignedReadout

/-- The scalar completion used after the radial change of variables.
A and B include the opposite square-root powers of the radial factor. -/
theorem radial {ι : Type*} (s : Finset ι) (p A B : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i)
    (t : ℝ) (hs : ∑ i ∈ s, p i * A i ^ 2 = t)
    (hc : ∑ i ∈ s, p i * (A i * B i) = t) :
    t ≤ ∑ i ∈ s, p i * B i ^ 2 := by
  have h : ∑ i ∈ s, 2 * (p i * (A i * B i)) ≤
      ∑ i ∈ s, (p i * A i ^ 2 + p i * B i ^ 2) := by
    apply sum_le_sum
    intro i hi
    nlinarith [mul_nonneg (hp i hi) (sq_nonneg (A i - B i))]
  rw [← mul_sum, sum_add_distrib, hs, hc] at h
  linarith

/-- Changing the reference makes the losses in the
second-moment and normalization bounds multiply only once. -/
theorem normalize (a c h : ℝ) (ha : 0 ≤ a)
    (hh : 0 ≤ h) (h1 : h ≤ 1) (hu : a ≤ 1+c*h) :
    a*(1+c*h) ≤ 1+(2*c+c^2)*h := by
  have hm := mul_le_mul_of_nonneg_right hu (show 0 ≤ 1+c*h by
    linarith)
  have h2 := mul_le_mul_of_nonneg_left
    (show h^2 ≤ h by nlinarith) (sq_nonneg c)
  nlinarith

end SignedReadout

#print axioms SignedReadout.radial
#print axioms SignedReadout.normalize
