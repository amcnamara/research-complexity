import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OutputCheck
open Finset

/-- Polynomial selectors can have arbitrary signs on failed records. -/
theorem cap {ι : Type*} (s : Finset ι) (L : ℝ) (g p : ι → ℝ)
    (h : ∀ i ∈ s, g i ≤ L) :
    L + ∑ i ∈ s, (g i - L) * p i ^ 2 ≤ L := by
  apply add_le_of_nonpos_right
  exact sum_nonpos fun i hi =>
    mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (h i hi)) (sq_nonneg _)

/-- On a good record compare the squared selector with a one-hot target. -/
theorem oneTerm (g L p y e : ℝ) (hl : 0 ≤ L) (hg : |g| ≤ L)
    (hy : |y| ≤ 1) (he : |p-y| ≤ e) (hu : e ≤ 1) :
    |(g-L) * p^2 - (g-L) * y^2| ≤ 6*L*e := by
  have h1 : |g-L| ≤ 2*L := by
    rw [abs_le] at hg ⊢
    constructor <;> linarith
  have h2 : |p+y| ≤ 3 := by
    rw [abs_le] at hy he ⊢
    constructor <;> linarith
  rw [← mul_sub, sq_sub_sq, abs_mul, abs_mul]
  calc
    _ ≤ (2*L)*(3*e) :=
      mul_le_mul h1 (mul_le_mul h2 he (abs_nonneg _) (by norm_num))
        (mul_nonneg (abs_nonneg _) (abs_nonneg _)) (by linarith)
    _ = _ := by ring

/-- An entrywise integrated approximation applies to every previous state
distribution and every unit-bounded nonnegative suffix column. -/
theorem boundary {ι : Type*} (s : Finset ι) (a b d : ι → ℝ)
    (ha : ∀ i ∈ s, |a i| ≤ 1) (hb : ∀ i ∈ s, |b i| ≤ 1) :
    |∑ i ∈ s, a i * d i * b i| ≤ ∑ i ∈ s, |d i| := by
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro i hi
  rw [abs_mul, abs_mul]
  exact (mul_le_of_le_one_right (mul_nonneg (abs_nonneg _) (abs_nonneg _)) (hb i hi)).trans
    (mul_le_of_le_one_left (abs_nonneg _) (ha i hi))

#print axioms cap
#print axioms oneTerm
#print axioms boundary
end OutputCheck
