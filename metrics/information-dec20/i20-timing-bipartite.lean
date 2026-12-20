import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

open Finset
namespace TimingBipartite

/-- Test the dual with one active row and the opposite sign vector
    scaled by p, setting the active row coordinate to u. -/
theorem row (u p a : ℝ) (hu : 0 < u)
    (test : u*p*p ≤ a*u^2 + u/2*p^2) : p^2 ≤ 2*u*a := by
  apply le_of_mul_le_mul_left _ hu
  nlinarith

/-- The two question alphabets can be combined as a disjoint sum.
    h is the deficit in squared response norm at a single question. -/
theorem defect {ι : Type*} (I : Finset ι) (p a h : ι → ℝ) (γ u v R : ℝ)
    (hg : 0 ≤ γ) (hh : ∀ i ∈ I, 0 ≤ h i)
    (weight : ∀ i ∈ I, γ * p i ≤ a i)
    (response : R ≤ ∑ i ∈ I, p i * h i)
    (dual : v ≤ ∑ i ∈ I, a i * (1 - h i))
    (total : ∑ i ∈ I, a i = u) :
    γ * R ≤ u - v := by
  calc
    _ ≤ γ * ∑ i ∈ I, p i * h i := mul_le_mul_of_nonneg_left response hg
    _ ≤ ∑ i ∈ I, a i * h i := by
      rw [mul_sum]
      apply sum_le_sum
      intro i hi
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (weight i hi) (hh i hi)
    _ ≤ u - v := by
      simp_rw [mul_sub, mul_one, sum_sub_distrib, total] at dual
      linarith

/-- Division-free final gain after the forward/backward Cauchy estimate. -/
theorem charged (γ u v b L R t : ℝ) (hg : 0 < γ) (hr0 : 0 ≤ R) (hl : 0 ≤ L)
    (loss : γ * R ≤ u - v) (h : t^2 ≤ L*R)
    (expand : b ≤ v + L + 2*t) :
    γ * (b-u) ≤ (γ+1)*L := by
  by_cases hr : 0 < R
  · have aux : 2*γ*t ≤ L+γ^2*R := by
      apply le_of_mul_le_mul_left _ hr
      nlinarith [sq_nonneg (γ*R-t)]
    nlinarith [mul_le_mul_of_nonneg_left loss hg.le,
      mul_le_mul_of_nonneg_left expand hg.le]
  · have hR : R = 0 := by linarith
    subst R
    have ht : t = 0 := by nlinarith [sq_nonneg t]
    subst t
    nlinarith [mul_le_mul_of_nonneg_left expand hg.le,
      mul_le_mul_of_nonneg_left loss hg.le]

#print axioms row
#print axioms defect
#print axioms charged
end TimingBipartite
