import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The bit projection argument. The kernel vector, classwise rounding
distribution and separating functional are supplied by the hand proof. -/
namespace BitViews
open Finset

/-- A mixed difference of absolute value one forces a large corner. -/
theorem corner (a b c d : ℝ) (h : d-b-c+a = 1) :
    1/4 ≤ d ∨ 1/4 ≤ -b ∨ 1/4 ≤ -c ∨ 1/4 ≤ a := by
  by_contra! hyp
  linarith

/-- The first two total errors are absorbed at finer classes.
    The final error is bounded by two signs times a small coefficient. -/
theorem gains (a b c t x y z u v : ℝ)
    (h : 1/8 ≤ t) (hc : 0 ≤ c) (hc' : c ≤ 1/32)
    (hz : -2 ≤ z)
    (hu : a*x+b*u = 0) (hv : b*y+c*v = 0) :
    1/16 ≤ t + a*x + b*(u+y) + c*(v+z) := by
  linarith [mul_le_mul_of_nonneg_left hz hc]

/-- The two simultaneous fields differentially encode w at a common
    baseline s. p and n are arbitrary input coefficients. -/
theorem physical (p n s w : ℝ) :
    p*((s+w)/2) + n*((s-w)/2) =
      s*((p+n)/2) + ((p-n)/2)*w := by ring

/-- Any one strictly separating normal has to predict the cancellation
    sign. The signed coefficient part annihilates the mean move. -/
theorem predict {I E : Type*} [Fintype I] [Fintype E]
    (s b gap : ℝ) (w : I → ℝ) (a z : E → ℝ) (move : I → E → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∑ i, w i = 1)
    (hm : ∀ e, ∑ i, w i * move i e = z e)
    (hk : ∑ e, a e * z e = 0)
    (hg : 0 < gap)
    (h : ∀ i, gap ≤ s*b + ∑ e, a e * move i e) :
    0 < s*b := by
  have bound := sum_le_sum (s := (univ : Finset I))
    (fun i _ => mul_le_mul_of_nonneg_left (h i) (hw i))
  have vanish : (∑ i, w i * ∑ e, a e * move i e) = 0 := by
    simp only [mul_sum]
    rw [sum_comm]
    simp_rw [mul_left_comm (w _) (a _) (move _ _), ← mul_sum, hm]
    exact hk
  simp only [mul_add, sum_add_distrib, ← sum_mul, hs, one_mul, vanish, add_zero] at bound
  exact hg.trans_le bound

#print axioms corner
#print axioms gains
#print axioms physical
#print axioms predict
end BitViews
