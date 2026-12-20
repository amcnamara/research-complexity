import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace UniformNoise
open Finset

/-- Summing over the selected words for a fixed source tuple cancels
    the importance weight even for very small nonzero probabilities. -/
theorem weighted {ι : Type*} (s : Finset ι) (r a : ι → ℝ)
    (h : ∀ i ∈ s, 0 < r i) :
    (∑ i ∈ s, (r i)^2 * (a i / r i)^2) = ∑ i ∈ s, (a i)^2 := by
  refine sum_congr rfl ?_
  intro i hi
  have hne := (h i hi).ne'
  field_simp

/-- Weighted Cauchy via nonnegative mean square residuals. -/
theorem average {ι : Type*} (s : Finset ι) (p v : ι → ℝ) (a b : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1)
    (ha : ∑ i ∈ s, p i*v i = a)
    (hb : ∑ i ∈ s, p i*(v i)^2 = b) : a^2 ≤ b := by
  have h : 0 ≤ ∑ i ∈ s, (p i*(v i)^2 - (2*a)*(p i*v i) + a^2*p i) := by
    refine sum_nonneg ?_
    intro i hi
    nlinarith only [mul_nonneg (hp i hi) (sq_nonneg (v i-a))]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, ha, hb, hs] at h
  nlinarith only [h]

/-- A change localized to within 2L of a true boundary leaves at least
    36L sites to the next observed boundary. -/
theorem bands (L a b c d : ℕ) (h : a+40*L ≤ b)
    (hl : c ≤ a+2*L) (hr : b ≤ d+2*L) : c+36*L ≤ d := by omega

/-- Each internal blank half has its change band strictly inside. -/
theorem splitBlank (L j : ℕ) (hl : 1 ≤ L) (hj : 8 ≤ j) :
    2*L < (j/2)*L ∧ 2*L < (j-j/2)*L := by
  constructor
  · exact Nat.mul_lt_mul_of_pos_right (by omega) hl
  · exact Nat.mul_lt_mul_of_pos_right (by omega) hl

#print axioms weighted
#print axioms average
#print axioms bands
#print axioms splitBlank
end UniformNoise
