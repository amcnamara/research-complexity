import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PhaseCriterion
open Finset

/-- Direct weighted second moment bound for the test f. -/
theorem norm {I : Type*} (s : Finset I) (p f : I → ℝ)
    (h : ∀ i ∈ s, 0 ≤ p i) (mass : ∑ i ∈ s, p i = 1) :
    (∑ i ∈ s, p i * |f i|)^2 ≤ ∑ i ∈ s, p i * (f i)^2 := by
  let a := ∑ i ∈ s, p i * |f i|
  have hv : ∀ i ∈ s, p i * |f i| * (2*a) ≤ p i * (f i)^2 + p i * a^2 := by
    intro i hi
    have u := mul_nonneg (h i hi) (sq_nonneg (|f i|-a))
    rw [sub_sq, sq_abs] at u
    linarith
  have v := sum_le_sum hv
  rw [← sum_mul, sum_add_distrib, ← sum_mul, mass] at v
  change a * (2 * a) ≤ _ at v
  change a^2 ≤ _
  linarith

/-- At least one real projection of the unit phase has large modulus. -/
theorem projections (x y : ℝ) (h : x^2+y^2 = 1) : 1 ≤ |x|+|y| := by
  have v : 1 ≤ (|x|+|y|)^2 := by
    rw [add_sq, sq_abs, sq_abs]
    linarith [mul_nonneg (abs_nonneg x) (abs_nonneg y)]
  by_contra! h'
  nlinarith [abs_nonneg x, abs_nonneg y]

theorem overlap (good outside total both : ℝ)
    (union : good+outside ≤ total+both)
    (left : 3*total ≤ 4*good) (right : total ≤ 2*outside) :
    total ≤ 4*both := by linarith

#print axioms norm
#print axioms projections
#print axioms overlap
end PhaseCriterion
