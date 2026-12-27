import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

/-! Finite last step of the robust distance bound. -/
namespace LiftReweight
noncomputable section
open Finset

variable {X S : Type} [Fintype X] [Fintype S]

/-- Moments of a character family suffice for the first-moment test.
Take x in event B when it lies in the chosen Hamming neighborhood. -/
theorem threshold_mass (rho u : X → ℝ) (chi : S → X → ℝ)
    (coef : S → ℝ) (B : X → Prop) [DecidablePred B] (T : ℝ)
    (positive : ∀ x, 0 ≤ rho x)
    (agree : ∀ s, ∑ x, rho x * chi s x = ∑ x, u x * chi s x)
    (minor : ∀ x, (if B x then T else 0) ≤ ∑ s, coef s * chi s x)
    (mean : ∑ x, u x * (∑ s, coef s * chi s x) ≤ 1) :
    T * (∑ x, if B x then rho x else 0) ≤ 1 := by
  have expand (p : X → ℝ) : ∑ x, p x * (∑ s, coef s * chi s x) =
      ∑ s, coef s * (∑ x, p x * chi s x) := by
    simp_rw [mul_sum, mul_left_comm (p _) (coef _)]
    rw [sum_comm]
  rw [expand] at mean
  calc
    _ = ∑ x, rho x * (if B x then T else 0) := by
      simp_rw [mul_sum, mul_ite, mul_zero, mul_comm T]
    _ ≤ ∑ x, rho x * (∑ s, coef s * chi s x) :=
      sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (minor x) (positive x)
    _ ≤ 1 := by
      simp_rw [expand, agree]
      exact mean

#print axioms threshold_mass
end
end LiftReweight
