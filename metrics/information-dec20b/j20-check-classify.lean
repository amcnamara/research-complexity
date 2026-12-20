import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LabelCheck

/-- Clip b into [0,v] and transfer the answer z to a true mass m
with true positive mass n. No division on the model-null set. -/
theorem weighted (m v n b z : ℝ) (hn : 0 ≤ n) (hm : n ≤ m)
    (hv : 0 ≤ v) (hz : 0 ≤ z) (hz' : z ≤ 1)
    (clip : v = 0 ∨ b ≤ 0 ∧ z = 0 ∨ b ≥ v ∧ z = 1 ∨ b = v*z) :
    |m*z-n| ≤ |b-n| + |m-v| := by
  rcases clip with h|⟨h,rfl⟩|⟨h,rfl⟩|h
  · subst v
    have mp := hn.trans hm
    apply abs_le.mpr
    constructor <;> nlinarith [mul_nonneg mp hz, mul_le_of_le_one_right mp hz',
      abs_nonneg (b-n), le_abs_self (m-0)]
  · rw [mul_zero, zero_sub, abs_neg, abs_of_nonneg hn]
    linarith [neg_le_abs (b-n), abs_nonneg (m-v)]
  · rw [mul_one, abs_of_nonneg (sub_nonneg.mpr hm)]
    linarith [le_abs_self (b-n), le_abs_self (m-v)]
  · rw [show m*z-n = b-n+(m-v)*z by rw [h]; ring]
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_of_nonneg hz]
    exact add_le_add le_rfl (mul_le_of_le_one_right (abs_nonneg _) hz')

/-- Completing the square for the sorted grid comparison. -/
theorem grid (p a step regret : ℝ) (hs : 0 ≤ step)
    (h : p^2/2 + step*p/2 - a*p + a^2/2 - step*a/2 ≤ regret) :
    |p-a|^2 ≤ 2*regret + step*|p-a| := by
  rw [sq_abs]
  nlinarith [mul_le_mul_of_nonneg_left (neg_le_abs (p-a)) hs]

#print axioms weighted
#print axioms grid
end LabelCheck
