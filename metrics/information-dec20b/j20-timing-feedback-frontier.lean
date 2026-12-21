import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

open Finset
namespace MedianFrontier

-- A set of nodes carrying little true mass receives little sampling mass.
theorem rare {ι : Type*} (s : Finset ι) (p r : ι → ℝ) (floor η : ℝ)
    (total : (s.card : ℝ) * floor ≤ η)
    (small : ∀ i ∈ s, p i ≤ floor)
    (tv : (∑ i ∈ s, r i) - ∑ i ∈ s, p i ≤ η) :
    ∑ i ∈ s, r i ≤ 2*η := by
  have h : ∑ i ∈ s, p i ≤ η := by
    apply (sum_le_sum small).trans
    rwa [sum_const, nsmul_eq_mul]
  linarith

-- At any cut only one exit may move mass from above to below it.
theorem boundary {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (old new : ι → ℝ) (j : ι) (hj : j ∈ s)
    (same : ∀ i ∈ s, i ≠ j → new i = old i)
    (t : ℝ) (h : |new j - old j| ≤ t) :
    |(∑ i ∈ s, new i) - ∑ i ∈ s, old i| ≤ t := by
  rw [← sum_sub_distrib, sum_eq_single_of_mem j hj]
  · exact h
  · intro i hi ne
    exact sub_eq_zero.mpr (same i hi ne)

-- Only two bracketing points per mean bucket are needed.
theorem bracket (lo x hi left middle right : ℝ)
    (a : lo ≤ x) (b : x ≤ hi) (c : hi-lo ≤ 1/200)
    (d : left ≤ middle) (e : middle ≤ right)
    (l : |left-lo| ≤ 1/200) (r : |right-hi| ≤ 1/200) :
    |middle-x| ≤ 1/100 := by
  rw [abs_le] at l r ⊢
  constructor <;> linarith

-- Sub-CDF and total are accurate to 1/500 of true mass.
theorem conditional (x p y z : ℝ) (hp : 0 < p) (hx : 0 ≤ x) (hxp : x ≤ p)
    (hy : |y-x| ≤ p/500) (hz : |z-p| ≤ p/500) :
    |y/z-x/p| ≤ 1/200 := by
  rw [abs_le] at hy hz ⊢
  have pos : 0 < z := by linarith
  have h : |y*p-x*z| ≤ p^2/250 := by
    rw [abs_le]
    have k := mul_le_mul_of_nonneg_right hz.1 hx
    have k' := mul_le_mul_of_nonneg_right hz.2 hx
    have k'' := mul_le_mul_of_nonneg_right hxp hp.le
    constructor <;> nlinarith [mul_le_mul_of_nonneg_right hy.1 hp.le,
      mul_le_mul_of_nonneg_right hy.2 hp.le]
  rw [abs_le] at h
  rw [div_sub_div _ _ pos.ne' hp.ne', le_div_iff₀ (mul_pos pos hp), div_le_iff₀ (mul_pos pos hp)]
  constructor <;> nlinarith [mul_le_mul_of_nonneg_right hz.1 hp.le]

#print axioms rare
#print axioms boundary
#print axioms bracket
#print axioms conditional
end MedianFrontier
