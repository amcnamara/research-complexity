import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueMasked
open Finset

/-- The mass of paths surviving the high-score test has large average.
Some fixed anchor inherits that mass without sending its index. -/
theorem anchor {I : Type} [Fintype I] [Nonempty I]
    (p good : I → ℝ) (a b : ℝ)
    (floor : (Fintype.card I : ℝ)*b ≤ ∑ i, p i)
    (removed : ∑ i, (p i - good i) ≤ (Fintype.card I : ℝ)*a) :
    ∃ i, b - a ≤ good i := by
  by_contra! h
  have ht : ∑ i, good i < ∑ _i : I, (b-a) :=
    sum_lt_sum_of_nonempty univ_nonempty (fun i _ => h i)
  rw [sum_const, nsmul_eq_mul, card_univ] at ht
  rw [sum_sub_distrib] at removed
  linarith

/-- Clear the positive denominator in the posterior incompatibility bound.
Here z is the conditional discrepancy on the bad prefix, times its mass. -/
theorem penalty (a b x y z : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hz : 0 ≤ z) (h : z ≤ 2*x+y) :
    a*b*z^2 ≤ (4*b+a)*(a*x^2+b*y^2) := by
  have sq : z^2 ≤ (2*x+y)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ (2*x+y)+z by linarith)]
  nlinarith only [mul_le_mul_of_nonneg_left sq (mul_nonneg ha hb), sq_nonneg (a*x-2*b*y)]

#print axioms anchor
#print axioms penalty
end ValueMasked
