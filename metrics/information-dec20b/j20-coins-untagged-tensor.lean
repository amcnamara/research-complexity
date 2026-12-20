import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UntaggedTensor
open Finset

/-- On averaging, E z = m and E z² ≤ 3m² force the event z ≥ m/2
to have probability at least 1/12. -/
theorem probe (z m : ℝ) (hm : 0 ≤ m) :
    m*z ≤ m^2/2 + z^2/12 + 3*m^2*(if z ≥ m/2 then 1 else 0) := by
  split
  · nlinarith [sq_nonneg (z-6*m)]
  · rename_i h
    nlinarith [mul_le_mul_of_nonneg_left (le_of_not_ge h) hm, sq_nonneg z]

theorem probe_tail (m p : ℝ) (hm : 0 < m)
    (av : m*m ≤ m^2/2 + 3*m^2/12 + 3*m^2*p) : 1/12 ≤ p := by
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hm)
  linarith

/-- The old and new factors must use the SAME sampling multiplier. -/
theorem sample_difference {I : Type*} (s : Finset I) (a b : ℝ) (z : I → ℝ) :
    (∏ i ∈ s, (1+z i))*a - (∏ i ∈ s, (1+z i))*b =
      ∑ t ∈ s.powerset, (∏ i ∈ t, z i)*(a-b) := by
  rw [← mul_sub, prod_one_add, sum_mul]

/-- Separate an edited slice into the contraction error and an old
value charged only where the retained coordinate changed. -/
theorem slice (u v c d B : ℝ) (hb : u^2 ≤ B) :
    (u*c-v*d)^2 ≤ 2*B*(c-d)^2 + 2*(u-v)^2*d^2 := by
  have h : (u*c-v*d)^2 ≤ 2*u^2*(c-d)^2+2*(u-v)^2*d^2 := by
    have he : (u*c-v*d)^2 + (u*(c-d)-(u-v)*d)^2 =
        2*u^2*(c-d)^2+2*(u-v)^2*d^2 := by ring
    nlinarith [sq_nonneg (u*(c-d)-(u-v)*d)]
  linarith [mul_le_mul_of_nonneg_right hb (sq_nonneg (c-d))]

#print axioms probe
#print axioms probe_tail
#print axioms sample_difference
#print axioms slice
end UntaggedTensor
