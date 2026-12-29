import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

open Finset
namespace CommonRestriction

/-- Count the squared Fourier tail once for each contained support test. -/
theorem cover {ι κ : Type} (s : Finset ι) (t : Finset κ)
    (w : ι → ℝ) (a : ι → κ → ℝ)
    (h : ∀ i ∈ s, w i ≤ ∑ j ∈ t, a i j) :
    (∑ i ∈ s, w i) ≤ ∑ j ∈ t, ∑ i ∈ s, a i j := by
  rw [sum_comm]
  exact sum_le_sum h

/-- The likelihood numerator on a bad event is controlled by the tail.
Here norm and tail are already raised to the same positive power. -/
theorem weightedFailure {ι : Type} (s : Finset ι)
    (mass norm tail : ι → ℝ) {a b : ℝ} (ha : 0 ≤ a)
    (h₁ : ∀ i ∈ s, mass i ≤ a * norm i)
    (h₂ : ∀ i ∈ s, norm i ≤ b * tail i) :
    (∑ i ∈ s, mass i) ≤ (a*b)*(∑ i ∈ s, tail i) := by
  rw [mul_sum]
  refine sum_le_sum ?_
  intro i hi
  rw [mul_assoc]
  exact (h₁ i hi).trans (mul_le_mul_of_nonneg_left (h₂ i hi) ha)

/-- Pointwise equality in the comparison of the two normalized laws. -/
theorem density {a b c A B C : ℝ} (ha : a ≠ 0)
    (hB : B ≠ 0) (hC : C ≠ 0) (h : b*b = a*c) :
    (b/B)*(b/B)/(a/A) = c/C * (A*C/(B*B)) := by
  rw [div_mul_div_comm, h, div_div_eq_mul_div, div_mul_div_comm]
  field_simp
  ring

/-- The reflected exponent supplies the lower bound at a common atom. -/
theorem reflect {z x y a b r : ℝ}
    (hz : a+b ≤ 2*z) (hs : x+y = 2*z) (hy : y ≤ b+3*r) :
    a-3*r ≤ x := by linarith

theorem shrink {m x a t r : ℝ} (ht : 0 ≤ t) (hu : t ≤ 1) (hr : 0 ≤ r)
    (hx : a-3*r ≤ x) (hm : t*x-r ≤ m) :
    t*a-4*r ≤ m := by
  linarith [mul_le_mul_of_nonneg_left hx ht, mul_le_mul_of_nonneg_right hu hr]

#print axioms cover
#print axioms weightedFailure
#print axioms density
#print axioms reflect
#print axioms shrink
end CommonRestriction
