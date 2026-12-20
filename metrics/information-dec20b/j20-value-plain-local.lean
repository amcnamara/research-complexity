import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalRates
open Finset
variable {I : Type*} [Fintype I]

/-- Reference inflation at one letter after restoring a bin. -/
theorem restore (p q h : I → ℝ) (B : ℝ)
    (hl : ∀ i, 0 ≤ h i) (hu : ∀ i, h i ≤ B)
    (A : ℝ) (hn : ∑ i, q i * h i ≤ A) :
    ∑ i, p i * h i ≤ A + B * ∑ i, |p i - q i| := by
  apply le_trans _ (add_le_add_right hn _)
  rw [mul_sum, ← sum_add_distrib]
  refine sum_le_sum fun i _ => ?_
  have a := mul_le_mul_of_nonneg_right (le_abs_self (p i - q i)) (hl i)
  have b := mul_le_mul_of_nonneg_left (hu i) (abs_nonneg (p i - q i))
  nlinarith only [a, b]

/-- Squared energy increment of one cell under refinement. -/
theorem energy (p x : I → ℝ) (m : ℝ)
    (hp : ∑ i, p i = 1) (hm : ∑ i, p i * x i = m) :
    (∑ i, p i * x i ^ 2) - m^2 = ∑ i, p i * (x i - m)^2 := by
  have term (i : I) : p i * (x i - m)^2 =
      p i * x i ^ 2 - (p i * x i) * (2*m) + p i * m^2 := by ring
  simp_rw [term, sum_add_distrib, sum_sub_distrib, ← sum_mul, hm, hp]
  ring

#print axioms restore
#print axioms energy
end LocalRates
