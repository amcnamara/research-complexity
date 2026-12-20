import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SideMemory
open Finset

/-- Zero integral bias lets a noisy prefix coefficient replace the original. -/
theorem rounding (a b y : ℝ) (h : a < b) :
    (b-y)/(b-a) * a + (y-a)/(b-a) * b = y := by
  have hn := sub_ne_zero.mpr h.ne'
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← add_div, div_eq_iff hn]
  ring

/-- Suffix acceptance integrated against a memory state's row mass. -/
theorem suffix {ι : Type*} (s : Finset ι) (q hit : ι → ℝ) (c : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i) (one : ∑ i ∈ s, q i = 1)
    (h : ∀ i ∈ s, hit i ≤ c) :
    ∑ i ∈ s, q i * hit i ≤ c := by
  calc
    _ ≤ ∑ i ∈ s, q i * c := by
      apply sum_le_sum
      intro i hi
      exact mul_le_mul_of_nonneg_left (h i hi) (hq i hi)
    _ = c := by rw [← sum_mul, one, one_mul]

/-- Marginal repair does not require a new decoder law. -/
theorem repair {ι : Type*} (s : Finset ι) (q : ι → ℝ) (a b : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i) (one : ∑ i ∈ s, q i = 1) :
    ∑ i ∈ s, |a*q i-b*q i| = |a-b| := by
  calc
    _ = ∑ i ∈ s, |a-b| * q i := by
      apply sum_congr rfl
      intro i hi
      rw [← sub_mul, abs_mul, abs_of_nonneg (hq i hi)]
    _ = _ := by rw [← mul_sum, one, mul_one]

#print axioms rounding
#print axioms suffix
#print axioms repair
end SideMemory
