import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Error and sign estimates for the two margin comparisons. -/
namespace ShiftMargin
open Finset

/-- Rounding one side against any normalized vector costs at most the sum of errors. -/
theorem roundSum {I : Type} [Fintype I] (u v b : I → ℝ) (h : I → ℝ)
    (hu : ∀ i, |u i| ≤ 1) (hv : ∀ i, |v i - b i| ≤ h i) :
    |∑ i, u i*v i - ∑ i, u i*b i| ≤ ∑ i, h i := by
  rw [← sum_sub_distrib]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [← mul_sub, abs_mul]
  exact (mul_le_mul_of_nonneg_right (hu i) (abs_nonneg _)).trans
    (by simpa only [one_mul] using (hv i))

/-- The projection of a forbidden point is impossible with bounded basis coefficients. -/
theorem collision {I : Type} [Fintype I] (c e h : I → ℝ) (delta value : ℝ)
    (hc : ∀ i, |c i| ≤ 1) (he : ∀ i, |e i| ≤ h i)
    (hs : ∑ i, h i < delta) (hv : 0 ≤ value)
    (hid : value + delta = ∑ i, c i * e i) : False := by
  have a : |∑ i, c i * e i| ≤ ∑ i, h i := by
    refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
    rw [abs_mul]
    exact (mul_le_mul_of_nonneg_right (hc i) (abs_nonneg _)).trans
      (by simpa only [one_mul] using (he i))
  have b := (le_abs_self _).trans a
  linarith

/-- Interior critical points cannot lose the strictly positive product in the limit. -/
theorem positiveProduct (p g t reg old oldReg : ℝ)
    (ht : 0 < t) (hp : 0 ≤ p) (hr : 0 ≤ reg)
    (h : p - t*g + t^2*reg ≤ -t*old + t^2*oldReg) :
    old - t*oldReg ≤ g ∧ p ≤ t*(g-old) + t^2*oldReg := by
  have a : 0 ≤ t^2*reg := mul_nonneg (sq_nonneg _) hr
  constructor
  · apply le_of_mul_le_mul_left _ ht
    nlinarith
  · nlinarith

/-- The coefficient of each orientation of a differing bit is nonnegative. -/
theorem orientation (s M : ℝ) (h : |s| ≤ M) (hm : 0 < M) :
    0 ≤ 1-s/M ∧ 0 ≤ 1+s/M := by
  obtain ⟨a,b⟩ := abs_le.mp h
  constructor
  · exact sub_nonneg.mpr ((div_le_iff₀ hm).mpr (by linarith))
  · have c : -1 ≤ s/M := (le_div_iff₀ hm).mpr (by linarith)
    linarith

/-- The separator product and the nonnegative residual give the shifted entries. -/
theorem pay (distance bitSum ux uy M delta : ℝ)
    (hm : 0 < M) (h : uy ≤ -M * delta) (e : bitSum = ux - uy) :
    distance-delta = ux/M + (-uy/M-delta) + (distance-bitSum/M) ∧
    0 ≤ -uy/M-delta := by
  constructor
  · rw [e]
    ring
  · exact sub_nonneg.mpr ((le_div_iff₀ hm).mpr (by linarith))

#print axioms roundSum
#print axioms collision
#print axioms positiveProduct
#print axioms orientation
#print axioms pay
end ShiftMargin
