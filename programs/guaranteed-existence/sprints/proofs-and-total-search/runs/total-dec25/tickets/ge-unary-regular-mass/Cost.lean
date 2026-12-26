import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace RegularCost
open Finset Real

-- Turn the packing count into a per-coordinate discount.
theorem pack (R m s : ℕ) (hr : 0 < R) (h : s ≤ R * m) :
    (7/8:ℝ)^m ≤ (1 - 1/(8*(R:ℝ)))^s := by
  have hR : (1:ℝ) ≤ R := by exact_mod_cast hr
  have hp : (0:ℝ) < R := by linarith
  have b0 : 0 ≤ 1 - 1/(8*(R:ℝ)) := by
    rw [sub_nonneg, div_le_iff₀ (by positivity)]
    linarith
  have b1 : 1 - 1/(8*(R:ℝ)) ≤ 1 := sub_le_self _ (by positivity)
  have low : (7/8:ℝ) ≤ (1 - 1/(8*(R:ℝ)))^R := by
    have aux := one_add_mul_le_pow
      (show (-2:ℝ) ≤ -(1/(8*(R:ℝ))) by linarith) R
    rw [sub_eq_add_neg]
    refine le_trans ?_ aux
    rw [mul_neg, ← mul_div_assoc, mul_one,
      show (R:ℝ)/(8*R) = 1/8 by field_simp; ring]
    norm_num
  have step := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 7/8) low m
  rw [← pow_mul] at step
  exact le_trans step (pow_le_pow_of_le_one b0 b1 h)

-- Uniform decay of the layer average when K = 13312 R.
theorem rate (R : ℝ) (hR : 1 ≤ R) :
    exp (416/(13312*R)) * ((1+(1-1/(8*R))^2)/2) ≤ exp (-(1/(32*R))) := by
  have pos : 0 < R := by linarith
  have d0 : 0 ≤ 1/(8*R) := by positivity
  have d1 : 1/(8*R) ≤ 1 := by
    rw [div_le_iff₀ (by positivity)]
    linarith
  have b : (1+(1-1/(8*R))^2)/2 ≤ exp (-(1/(16*R))) := by
    refine le_trans ?_ (Real.add_one_le_exp _)
    have eq : 1/(16*R) = 1/(8*R)/2 := by ring
    rw [eq]
    nlinarith [mul_nonneg d0 (sub_nonneg.mpr d1)]
  refine (mul_le_mul_of_nonneg_left b (exp_pos _).le).trans ?_
  rw [← exp_add, show 416/(13312*R) + -(1/(16*R)) = -(1/(32*R)) by ring]

theorem wide (R : ℝ) (hR : 1 ≤ R) (t q : ℕ) (ht : q ≤ t) :
    432 * ((t:ℝ)+1) * exp (-(1/(32*R)))^t ≤
      432 * (64*R) * exp (-((q:ℝ)/(64*R))) := by
  have pos : 0 < R := by linarith
  have bound : (t:ℝ)+1 ≤ (64*R)*exp ((t:ℝ)/(64*R)) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (by positivity))
    rw [mul_add, mul_div_cancel₀ _ (show 64*R ≠ 0 by positivity)]
    linarith
  have narrow : (q:ℝ) ≤ t := by exact_mod_cast ht
  refine le_trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left bound (by norm_num : (0:ℝ) ≤ 432)) (by positivity)) ?_
  rw [← exp_nat_mul, ← mul_assoc, mul_assoc (432*(64*R)), ← exp_add]
  rw [show (t:ℝ)/(64*R) + (t:ℝ)* -(1/(32*R)) = -((t:ℝ)/(64*R)) by ring]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  exact exp_le_exp.mpr (neg_le_neg (div_le_div_of_nonneg_right narrow (by positivity)))

-- Sum the estimates on arbitrary coefficients after the single substitution.
theorem realMass {I : Type*} (s : Finset I) (c charge : I → ℝ) (peak : ℝ)
    (h : 0 < peak) (identity : ∑ i ∈ s, c i * charge i = 1)
    (bound : ∀ i ∈ s, |charge i| ≤ peak) :
    1 / peak ≤ ∑ i ∈ s, |c i| := by
  rw [div_le_iff₀ h, sum_mul]
  calc
    1 = |∑ i ∈ s, c i * charge i| := by rw [identity, abs_one]
    _ ≤ ∑ i ∈ s, |c i * charge i| := abs_sum_le_sum_abs _ _
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (bound i hi) (abs_nonneg _)

#print axioms pack
#print axioms rate
#print axioms wide
#print axioms realMass
end RegularCost
