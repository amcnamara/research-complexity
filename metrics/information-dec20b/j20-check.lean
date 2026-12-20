import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CubicReview

/-- Two unit translations acting on a terminal test value. -/
theorem translation (a b c q r d f : ℝ) :
    Real.exp (a+q) * (Real.exp (b+d+r) * f) =
    Real.exp (-(c-a-b)) * (Real.exp (c+(q+r+d)) * f) := by
  rw [← mul_assoc, ← mul_assoc, ← Real.exp_add, ← Real.exp_add]
  congr 2
  ring

/-- The commutation defect is measured by three bounded observables. -/
theorem defect (r s t x f g h : ℝ) :
    (r*s-x*t)*f = r*(s*f-g) + (r*g-x*h) - x*(t*f-h) := by ring

/-- In the eigenbasis of the difference of two square roots, the
diagonal factors of their sum dominate the absolute eigenvalues. -/
theorem squareRoot {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i) :
    ∑ i ∈ s, (a i - b i)^2 ≤ ∑ i ∈ s, |(a i - b i)*(a i + b i)| := by
  apply Finset.sum_le_sum
  intro i _
  rw [abs_mul, abs_of_nonneg (add_nonneg (ha i) (hb i))]
  have h : |a i - b i| ≤ a i + b i := abs_sub_le_iff.mpr (by
    constructor <;> linarith [ha i, hb i])
  rw [← sq_abs, pow_two]
  exact mul_le_mul_of_nonneg_left h (abs_nonneg _)

/-- A single threshold on the restricted absolute matrix bounds
each surviving leverage and the discarded trace. -/
theorem threshold {ι : Type*} (s : Finset ι) (a w : ι → ℝ) (t m : ℝ)
    (ha : ∀ i, 0 ≤ a i) (hw : ∀ i, 0 ≤ w i)
    (h : ∑ i ∈ s, a i * w i ≤ m) :
    t * (∑ i ∈ s, if t < a i then w i else 0) ≤ m := by
  rw [Finset.mul_sum]
  refine le_trans (Finset.sum_le_sum ?_) h
  intro i _
  split
  · exact mul_le_mul_of_nonneg_right (by assumption : t < a i).le (hw i)
  · rw [mul_zero]
    exact mul_nonneg (ha i) (hw i)

#print axioms translation
#print axioms defect
#print axioms squareRoot
#print axioms threshold
end CubicReview
