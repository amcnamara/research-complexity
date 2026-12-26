import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The local comparison and the fixed-degree branching potential. -/

namespace Estimate
open Finset
variable {I J : Type} [Fintype I] [Fintype J]

theorem centre (w x : J → ℝ) (z : ℝ) (mean : ∑ j, w j*x j = z) :
    (1 - ∑ j, w j)*z^2 + (∑ j, w j*(x j-z)^2) =
    (∑ j, w j*x j^2) - z^2 := by
  have h : (∑ j, w j*(x j-z)^2) =
      (∑ j, w j*x j^2) + (∑ j, w j)*z^2 - (∑ j, w j*x j)*(2*z) := by
    rw [sum_mul, sum_mul, ← sum_add_distrib, ← sum_sub_distrib]
    exact sum_congr rfl fun _ _ => by ring
  rw [h, mean]
  ring

/-- The column surplus and each missing row mass must be nonnegative
    in the application. The row mean is not divided by its mass. -/
theorem transfer (p z : I → ℝ) (w : I → J → ℝ) (a x : J → ℝ) (k : ℝ)
    (mean : ∀ i, ∑ j, w i j*x j = z i) :
    (∑ j, (k^2*a j - ∑ i, p i*w i j)*x j^2) +
      (∑ i, p i*((1 - ∑ j, w i j)*z i^2 + ∑ j, w i j*(x j-z i)^2)) =
    k^2*(∑ j, a j*x j^2) - ∑ i, p i*z i^2 := by
  have h : (∑ i, p i*((1 - ∑ j, w i j)*z i^2 + ∑ j, w i j*(x j-z i)^2)) =
      (∑ j, (∑ i, p i*w i j)*x j^2) - ∑ i, p i*z i^2 := by
    simp_rw [fun i => centre (w i) x (z i) (mean i), mul_sub]
    rw [sum_sub_distrib]
    congr 1
    simp_rw [mul_sum, sum_mul]
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
  rw [h, ← add_sub_assoc, ← sum_add_distrib, mul_sum]
  congr 1
  exact sum_congr rfl fun _ _ => by ring

theorem radius (k δ a b : ℝ) (hk : 1 ≤ k) (hd : 0 ≤ δ)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    1 + k*(δ+(1+δ)*(a+b)+k*a*b) ≤ (1+k*δ)*(1+k*a)*(1+k*b) := by
  have hn : 0 ≤ k := by linarith
  have h := mul_nonneg (mul_nonneg hn hd)
    (add_nonneg (mul_nonneg (sub_nonneg.mpr hk) (add_nonneg ha hb))
      (mul_nonneg (sq_nonneg k) (mul_nonneg ha hb)))
  linarith only [h]

/-- The only nonconstant multiplier of an inherited energy is Y squared. -/
theorem fourth (a b c d X Y H Z : ℝ) (mass : a+b+c+d = 1)
    (mix : a+b*X+c*Y+d*X*Y = H) :
    (b+d*Y^2)*(1-X^2) + (c+d)*(1-Y^2) +
      (a*(1-H)^2+b*(X-H)^2+c*(Y-H)^2+d*(X*Y-H)^2) +
      (H-Z)*(H+Z) = 1-Z^2 := by
  linear_combination (1+H^2)*mass - 2*H*mix

theorem finish (h z : ℝ) :
    4*(1-h) + h*(2*(1-z)^2+(1-z^2)^2+(1-(z^2)^2)) = 4*(1-h*z) := by
  ring

#print axioms centre
#print axioms transfer
#print axioms radius
#print axioms fourth
#print axioms finish
end Estimate
