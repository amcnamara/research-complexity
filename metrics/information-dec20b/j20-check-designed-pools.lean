import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DesignedPoolCheck
open Finset

/-- Loss from a slightly changed reference at the constant column. -/
theorem reference (a e : ℝ) (he : 0 ≤ e) (hu : e ≤ 1/2)
    (hb : a * (1-e) ≤ 1) : a-1 ≤ 2*e := by
  apply le_of_mul_le_mul_right _ (show 0 < 1-e by linarith)
  nlinarith [mul_nonneg he (sub_nonneg.mpr hu)]

/-- Recombine the zero-sum columns with the original constant column.
    The auxiliary reference is used only in this squared norm. -/
theorem gram {ι : Type} (s : Finset ι) (r f g : ι → ℝ) (c η : ℝ)
    (hr : (∑ i ∈ s, r i ^ 2) = 1)
    (hf : (∑ i ∈ s, r i * f i) = 0)
    (hg : (∑ i ∈ s, r i * g i) = 0)
    (he : (∑ i ∈ s, f i ^ 2) ≤ 2*η) :
    (∑ i ∈ s, (c*(r i + f i) + g i)^2) ≤
      (1+4*η)*c^2 + 2*(∑ i ∈ s, g i^2) := by
  calc
    _ ≤ ∑ i ∈ s, (c^2 * r i^2 + 2*c^2*(r i*f i) + 2*c*(r i*g i)
        + 2*c^2 * f i^2 + 2*g i^2) := by
      apply sum_le_sum
      intro i _
      nlinarith only [sq_nonneg (c*f i-g i)]
    _ ≤ _ := by
      simp only [sum_add_distrib, ← mul_sum, hr, hf, hg]
      nlinarith only [mul_le_mul_of_nonneg_left he (sq_nonneg c)]

#print axioms reference
#print axioms gram
end DesignedPoolCheck
