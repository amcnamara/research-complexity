import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HullEstimation
open Finset
variable {ι : Type*} [Fintype ι]

theorem fit (truth fitData rounded obs : ι → ℝ) (grid : ℝ)
    (good : ∑ i, |rounded i - truth i| ≤ grid)
    (best : ∑ i, |fitData i - obs i| ≤ ∑ i, |rounded i - obs i|) :
    ∑ i, |fitData i - truth i| ≤ 2 * (∑ i, |truth i - obs i|) + grid := by
  have h₁ : (∑ i, |fitData i - truth i|) ≤
      (∑ i, |fitData i - obs i|) + ∑ i, |truth i - obs i| := by
    rw [← sum_add_distrib]
    apply sum_le_sum
    intro i _
    rw [abs_sub_comm (truth i)]
    exact abs_sub_le _ _ _
  have h₂ : (∑ i, |rounded i - obs i|) ≤
      (∑ i, |rounded i - truth i|) + ∑ i, |truth i - obs i| := by
    rw [← sum_add_distrib]
    exact sum_le_sum fun i _ => abs_sub_le _ _ _
  linarith

-- i ranges over bin / moment pairs. The coefficients may depend on the mixture.
theorem uniformCost (a v : ι → ℝ) (R U V P Q b d : ℝ)
    (aBound : ∀ i, |a i| ≤ R)
    (change : P - Q = ∑ i, a i * v i)
    (hU : |U-P| ≤ b) (hV : |V-Q| ≤ d) :
    |U-V| ≤ b + R * (∑ i, |v i|) + d := by
  have h : |P-Q| ≤ R * (∑ i, |v i|) := by
    rw [change, mul_sum]
    apply le_trans (abs_sum_le_sum_abs _ _)
    exact sum_le_sum fun i _ => by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_right (aBound i) (abs_nonneg _)
  have hv : |Q-V| ≤ d := by rwa [abs_sub_comm]
  exact le_trans (abs_sub_le U Q V)
    (add_le_add (le_trans (abs_sub_le U P Q) (add_le_add hU h)) hv)

theorem excess (selected opt approxSelected approxOpt e : ℝ)
    (h₁ : |selected - approxSelected| ≤ e) (h₂ : |opt - approxOpt| ≤ e)
    (h₃ : approxSelected ≤ approxOpt) : selected ≤ opt + 2*e := by
  linarith [(abs_le.mp h₁).2, (abs_le.mp h₂).1]

#print axioms fit
#print axioms uniformCost
#print axioms excess
end HullEstimation
