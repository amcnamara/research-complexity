import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! The common-sign calculation in i20-mix-vanishing.
    Conditional mean and entropy inputs are explicit. -/
namespace MatchedSigns
open Finset

-- For the auxiliary common sign, given the observed pair.
theorem residual_identity (a b r : ℝ) (ha : a^2 = 1) (hb : b^2 = 1) :
    a*b - r*(a+b)*(r*(a+b)/(1+r^2)) + r^2 =
      (1-r^2)/(1+r^2) * (a*b-r^2) := by
  have hp : 0 < 1 + r^2 := by positivity
  field_simp
  linarith only [congrArg (fun x : ℝ => r^2*x) ha, congrArg (fun x : ℝ => r^2*x) hb]

variable {I : Type} [Fintype I]

-- The index combines a matched coordinate with a latent configuration.
-- Its weight is the latent probability, repeated for each coordinate.
theorem sector (a b w : I → ℝ) (h : ∀ i, 0 ≤ w i) (t d e : ℝ)
    (ht : 0 ≤ t) (hu : t < 1)
    (residual : (1-t)/(1+t)*e = ∑ i, w i * (a i * b i))
    (entropy : ∑ i, w i * ((a i ^ 2 + b i ^ 2) / 2) ≤ d) :
    |e| ≤ (1+t)/(1-t)*d := by
  have lower : |∑ i, w i * (a i * b i)| ≤ d := by
    refine le_trans (abs_sum_le_sum_abs _ _) (le_trans (sum_le_sum ?_) entropy)
    intro i _
    rw [abs_mul, abs_of_nonneg (h i)]
    apply mul_le_mul_of_nonneg_left _ (h i)
    exact abs_le.mpr ⟨by nlinarith [sq_nonneg (a i + b i)],
      by nlinarith [sq_nonneg (a i - b i)]⟩
  have hp : 0 < 1+t := by linarith
  have hm : 0 < 1-t := by linarith
  rw [← residual, abs_mul, abs_of_pos (div_pos hm hp)] at lower
  rw [div_mul_eq_mul_div, div_le_iff₀ hp] at lower
  rw [div_mul_eq_mul_div, le_div_iff₀ hm]
  linarith

theorem centered (d b t m : ℝ) (hd : 0 ≤ d) (_hb : 0 ≤ b)
    (hbu : b ≤ 1/20) (ht : 0 ≤ t) (htu : t ≤ 1/10)
    (charge : 3/4*(1-t*b)*|m| ≤ (1 + 2*t + 2*(1+t)/(1-t))*d) :
    |m| ≤ 5*d := by
  have hi : 2*(1+t)/(1-t) ≤ 22/9 := by
    rw [div_le_iff₀ (by linarith : 0 < 1-t)]
    linarith
  have hh : 1 + 2*t + 2*(1+t)/(1-t) ≤ 37/10 := by linarith
  have better : 37/50 ≤ 3/4*(1-t*b) := by
    nlinarith [mul_le_mul_of_nonneg_left hbu ht]
  linarith only [charge, mul_le_mul_of_nonneg_right hh (show 0 ≤ d from hd),
    mul_le_mul_of_nonneg_right better (abs_nonneg m)]

#print axioms residual_identity
#print axioms sector
#print axioms centered
end MatchedSigns
