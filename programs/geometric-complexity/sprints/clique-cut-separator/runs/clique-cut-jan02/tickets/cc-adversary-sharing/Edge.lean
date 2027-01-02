import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Edge

/-- One contribution after restricting the two control positions to zero. -/
theorem mask (r j : ℝ) :
    2*(r*(r-1)/2) - r*((r-1)*j) + (r*r-r)*(j*(j-1)/2) =
    r*(r-1)*((j-1)*(j-2)/2) := by ring

open Finset

/-- The midpoint is fixed within this one context. The weights z are
    already centered over the names in the active position. -/
theorem conditional {ι : Type} (I : Finset ι) (z h d : ι → ℝ) (offset : ℝ)
    (mean : ∑ i ∈ I, z i = 0)
    (bounds : ∀ i ∈ I, 2*|z i*(h i+offset)| ≤ d i) :
    2*|∑ i ∈ I, z i * h i| ≤ ∑ i ∈ I, d i := by
  have he : ∑ i ∈ I, z i*(h i+offset) = ∑ i ∈ I, z i*h i := by
    simp_rw [mul_add]
    rw [sum_add_distrib, ← sum_mul, mean, zero_mul, add_zero]
  rw [← he]
  have le₁ := sum_le_sum (s := I) (f := fun i => 2*(z i*(h i+offset))) (g := d)
    (fun i hi => le_trans (mul_le_mul_of_nonneg_left (le_abs_self _) (by norm_num))
      (bounds i hi))
  have le₂ := sum_le_sum (s := I) (f := fun i => 2*(-(z i*(h i+offset)))) (g := d)
    (fun i hi => le_trans (mul_le_mul_of_nonneg_left (neg_le_abs _) (by norm_num))
      (bounds i hi))
  rw [← mul_sum] at le₁
  rw [← mul_sum, sum_neg_distrib] at le₂
  rcases le_total (∑ i ∈ I, z i*(h i+offset)) 0 with hz | hz
  · rwa [abs_of_nonpos hz]
  · rwa [abs_of_nonneg hz]

#print axioms mask
#print axioms conditional
end Edge
