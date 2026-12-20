import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenGaussian
open Finset

/-- Scalar quadratic form of the replica comparison. -/
theorem paired (z w z2 w2 : ℝ) :
    (z2+w2-2*z*w)/2 =
      ((z2-z^2)+(w2-w^2)+(z-w)^2)/2 := by ring

/-- Expected operator clipping cost charged to the trace. -/
theorem traceCost {ι : Type*} (s : Finset ι) (weight drop : ι → ℝ)
    (l n : ℝ) (pos : ∀ i ∈ s, 0 ≤ weight i)
    (loss : ∀ i ∈ s, 3*l/4 ≤ drop i)
    (budget : ∑ i ∈ s, drop i * weight i ≤ n) :
    3*l/4 * (∑ i ∈ s, weight i) ≤ n := by
  rw [mul_sum]
  exact le_trans (sum_le_sum (fun i hi =>
    mul_le_mul_of_nonneg_right (loss i hi) (pos i hi))) budget

/-- Balancing a retained count shift preserves the signal count. -/
theorem balance (p b w h shift : ℝ) :
    (w+shift) - p*((w+shift)+(h-shift)-b) = (w-p*(w+h-b))+shift := by ring

/-- Lower bound from the difference of the two stochastic output rows. -/
theorem templates (a b : ℝ) (hb : 0 ≤ b) (hd : a-b=1/2) :
    6/512 ≤ (a+b)*(1/2)*(1/4)*(3/16) := by linarith

theorem attenuation (t : ℝ) :
    t^2*(15/512)*(6/512)/(2*(15/512-6/512)) = 5*t^2/512 := by ring

#print axioms paired
#print axioms traceCost
#print axioms balance
#print axioms templates
#print axioms attenuation
end HiddenGaussian
