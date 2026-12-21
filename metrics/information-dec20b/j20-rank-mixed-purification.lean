import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedClock
open Finset

/-- The cost of the positive endpoint and the successive differences pays
    for the negative endpoint. Apply per real component to the path. -/
theorem path {ι : Type} (s : Finset ι) (u : ι → ℝ)
    (h : 0 < (s.card : ℝ)) :
    (∑ i ∈ s, u i)^2 ≤ (s.card : ℝ) * ∑ i ∈ s, (u i)^2 := by
  set n := (s.card : ℝ)
  set v := ∑ i ∈ s, u i
  have hsum : 0 ≤ ∑ i ∈ s, ((n*n)*(u i)^2 - (2*n*v)*u i + v^2) := by
    apply sum_nonneg
    intro i _
    nlinarith [sq_nonneg (n*u i-v)]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, sum_const,
      nsmul_eq_mul] at hsum
  change 0 ≤ n*n*(∑ i ∈ s, (u i)^2) - 2*n*v*v + n*v^2 at hsum
  apply le_of_mul_le_mul_left _ h
  linarith

/-- Lost squared vector norm for the two commuting marginal clips. -/
theorem clip (a b : ℝ) (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (hb' : b ≤ 1) :
    (1-a*b)^2 ≤ 1-a^2+(1-b^2) := by
  have hp : 0 ≤ a*b := mul_nonneg ha hb
  have hq : a*b ≤ 1 := by nlinarith
  have hr := mul_nonneg (show 0 ≤ 1-a^2 by nlinarith)
    (show 0 ≤ 1-b^2 by nlinarith)
  nlinarith [mul_nonneg hp (sub_nonneg.mpr hq)]

/-- Here q is the total squared norm and s the signed expectation
    on the smaller endpoint sector after projection. -/
theorem arm (q s a e t : ℝ) (sector : q+s ≤ 1-a+2*e)
    (hidden : -t ≤ s) : q ≤ 1-a+2*e+t := by
  linarith

/-- A preserved inner product forbids shrinking both arms. -/
theorem incompatible (l r a e t : ℝ)
    (hl : l ≤ 1-a+2*e+t) (hr : r ≤ 1-a+2*e+t)
    (cross : 2*(1-e) ≤ l+r) (gap : 3*e+t < a) : False := by
  linarith

#print axioms path
#print axioms clip
#print axioms arm
#print axioms incompatible
end MixedClock
