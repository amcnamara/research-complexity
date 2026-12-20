import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith

namespace DerivativeCheck
open Real Finset

/-- A finite variational lower bound with a constant cost, allowing zero
    conditional mass at a center of positive marginal mass. -/
theorem massBound (p q f : ℝ) (hp : 0 ≤ p) (hq : 0 < q) :
    p*(f+1)-q*exp f ≤ p*log (p/q) := by
  rcases hp.eq_or_lt with h | h
  · rw [← h]
    simp [mul_pos hq (exp_pos f) |>.le]
  have r := log_le_sub_one_of_pos (div_pos (exp_pos f) (div_pos h hq))
  rw [log_div (exp_pos f).ne' (div_pos h hq).ne', log_exp] at r
  have t := mul_le_mul_of_nonneg_left r hp
  rw [div_div_eq_mul_div, mul_sub, mul_sub, mul_div_cancel₀ _ h.ne'] at t
  linarith

/-- Apply the preceding bound with f zero off the good ball and equal to
    minus log of its marginal mass on the ball. -/
theorem menu {I : Type*} [Fintype I] (p q f : I → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 < q i)
    (ht : ∑ i, p i = 1) (he : ∑ i, q i * exp (f i) ≤ 2)
    (a : ℝ) (ha : a/2 ≤ ∑ i, p i * f i) :
    a ≤ 2*((∑ i, p i * log (p i / q i)) + 1) := by
  have h := sum_le_sum (s := univ) (fun i _ => massBound (p i) (q i) (f i) (hp i) (hq i))
  simp only [mul_add, mul_one, sum_sub_distrib, sum_add_distrib, ht] at h
  linarith

#print axioms massBound
#print axioms menu
end DerivativeCheck
