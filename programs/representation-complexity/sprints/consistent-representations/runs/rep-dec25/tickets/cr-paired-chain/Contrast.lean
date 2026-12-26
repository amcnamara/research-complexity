import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Contrast

/-- Weak link interpolation by one real constant site. -/
theorem ratio (t : ℝ) :
    (t+1)*(t+4) = (t+2)^2+t ∧
    8*((t+1)*(t+4)) ≤ 9*(t+2)^2 := by
  constructor
  · ring
  · nlinarith [sq_nonneg (t-2)]

/-- Cancellation with a bounded tail, after rescaling by the top power. -/
theorem residual {I : Type} [Fintype I]
    (A b : ℝ) (f : I → ℝ) (hf : ∀ i, |f i| ≤ b)
    (h : A + ∑ i, f i = 0) :
    |A| ≤ Fintype.card I * b := by
  have e : A = -(∑ i, f i) := by linarith
  rw [e, abs_neg]
  refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
  simpa using (Finset.sum_le_sum (s := Finset.univ)
    (f := fun i => |f i|) (g := fun _ => b) (fun i _ => hf i))

/-- Lower bound for a strictly positive root after removing powers
of Y. The constant term has magnitude at least one. -/
theorem separation {I : Type} [Fintype I] (x c J : ℝ) (w a : I → ℝ)
    (hc : 1 ≤ |c|) (hx : 0 ≤ x) (hw : ∀ i, |w i| ≤ x)
    (ha : ∑ i, |a i| ≤ J)
    (h : c + ∑ i, a i * w i = 0) : 1 ≤ J * x := by
  have e : c = -(∑ i, a i * w i) := by linarith
  rw [e, abs_neg] at hc
  calc
    _ ≤ |∑ i, a i * w i| := hc
    _ ≤ ∑ i, |a i * w i| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, |a i| * x := Finset.sum_le_sum (fun i _ => by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hw i) (abs_nonneg _))
    _ = (∑ i, |a i|) * x := by rw [Finset.sum_mul]
    _ ≤ J * x := mul_le_mul_of_nonneg_right ha hx

#print axioms ratio
#print axioms residual
#print axioms separation
end Contrast
