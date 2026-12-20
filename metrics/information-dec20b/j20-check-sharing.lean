import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith

namespace SharingCheck
open Real

/-- A successful fair choice pays half the branch product before averaging. -/
theorem hit (v : ℝ) (hv : 0 ≤ v) (hu : v ≤ 1) :
    (1 + exp (-v))/2 ≤ 1 - v/4 := by
  rw [exp_neg]
  have h : (exp v)⁻¹ ≤ 1 - v/2 := by
    rw [inv_eq_one_div, div_le_iff₀ (exp_pos v)]
    have ha := mul_le_mul_of_nonneg_left (add_one_le_exp v) (show 0 ≤ 1-v/2 by linarith)
    nlinarith [mul_le_mul_of_nonneg_left hu hv]
  linarith

/-- Write a and b for square roots of branch probabilities.
The affinity factor c times the fair-choice cost contracts even at a deterministic fork. -/
theorem localDrop (a b c : ℝ) (h : a^2 + b^2 = 1) (hc : 2*c^2 = (a+b)^2) :
    c * (1 - (a*b)^2/4) ≤ 15/16 := by
  have ht : a*b ≤ 1/2 := by nlinarith [sq_nonneg (a-b)]
  have hw : -(1/2) ≤ a*b := by nlinarith [sq_nonneg (a+b)]
  have hu : (a*b)^2 ≤ 1/4 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr ht) (sub_nonneg.mpr hw)]
  have hm : c ≤ 7/8 + (a*b)^2/2 := by
    nlinarith [sq_nonneg (1-c), sq_nonneg (a*b-1/2)]
  have hp : 0 ≤ 1 - (a*b)^2/4 := by linarith
  have hl := mul_le_mul_of_nonneg_right hm hp
  nlinarith [sq_nonneg ((a*b)^2 - 1/4)]

#print axioms hit
#print axioms localDrop
end SharingCheck
