import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HeaderRedraw
open Finset

/-- Sign of the numerator of the derivative of the scaled multiplier. -/
theorem positive (r e d x : ℝ) (he : 0 < e) (sum : r+e=1)
    (h : d=r*x+e) : 0 < r*d + e*d^2 - r*x := by
  have eq : r*d + e*d^2 - r*x = e*(d^2-d+1) := by
    linarith [congrArg (fun z => z*d) sum]
  rw [eq]
  exact mul_pos he (by nlinarith [sq_nonneg (2*d-1)])

theorem average {ι : Type*} (s : Finset ι) (p x v logOut : ι → ℝ) (e : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (total : ∑ i ∈ s, p i = 1)
    (norm : ∑ i ∈ s, p i * x i = 1) (hv : 0 < ∑ i ∈ s, p i * v i)
    (step : ∀ i ∈ s, v i - 1 - e^2*(x i - 1) ≤ e*logOut i) :
    Real.log (∑ i ∈ s, p i * v i) ≤ e * ∑ i ∈ s, p i * logOut i := by
  have h : ∑ i ∈ s, (p i * v i - p i - e^2*(p i * x i-p i)) ≤
      ∑ i ∈ s, e * (p i * logOut i) := by
    apply sum_le_sum
    intro i hi
    linarith [mul_le_mul_of_nonneg_left (step i hi) (hp i hi)]
  rw [sum_sub_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum,
      sum_sub_distrib, total, norm] at h
  linarith [Real.log_le_sub_one_of_pos hv]

#print axioms positive
#print axioms average
end HeaderRedraw
