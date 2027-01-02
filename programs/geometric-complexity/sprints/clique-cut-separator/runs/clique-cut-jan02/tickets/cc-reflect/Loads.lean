import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReflectLoads
open Finset

/-- A matched pair has disjoint threshold sets even when its entry is positive. -/
theorem disjoint (a b R : ℝ) (ha : 0 ≤ a) (small : a*b ≤ 1)
    (active : 1 < a*R) : ¬ R < b := by
  intro h
  linarith [mul_le_mul_of_nonneg_left h.le ha]

/-- A sufficiently large crossed entry forces a threshold intersection. -/
theorem intersect {I : Type*} (S : Finset I) (a b : I → ℝ) (R : ℝ) (hr : 0 ≤ R)
    (ha : ∀ i ∈ S, 0 ≤ a i ∧ a i ≤ 1)
    (hb : ∀ i ∈ S, 0 ≤ b i ∧ b i ≤ R^2)
    (big : (S.card : ℝ)*R < ∑ i ∈ S, a i*b i) :
    ∃ i ∈ S, 1 < a i*R ∧ R < b i := by
  by_contra no
  have upper : ∑ i ∈ S, a i*b i ≤ ∑ _i ∈ S, R := by
    apply sum_le_sum
    intro i hi
    by_cases h : 1 < a i*R
    · have lim : b i ≤ R := le_of_not_gt fun h' => no ⟨i,hi,h,h'⟩
      exact le_trans (mul_le_of_le_one_left (hb i hi).1 (ha i hi).2) lim
    · calc
        a i*b i ≤ a i*R^2 := mul_le_mul_of_nonneg_left (hb i hi).2 (ha i hi).1
        _ = a i*R*R := by ring
        _ ≤ R := mul_le_of_le_one_left hr (le_of_not_gt h)
  rw [sum_const, nsmul_eq_mul] at upper
  exact (not_lt_of_ge upper) big

/-- A column digit block reads an affine function of the unprinted tail. -/
theorem interpolate (a b p q h : ℝ) :
    a*((1-h)*p+h*q)+b = (1-h)*(a*p+b)+h*(a*q+b) := by ring

#print axioms disjoint
#print axioms intersect
#print axioms interpolate
end ReflectLoads
