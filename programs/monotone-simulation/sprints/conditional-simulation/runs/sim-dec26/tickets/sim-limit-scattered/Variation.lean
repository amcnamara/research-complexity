import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SliceVariation

open Finset

/-- A decrease of the product with an increasing [0,1] response
    costs at most the positive part of the original decrease. -/
theorem drop (b c g h : ℝ) (hc : 0 ≤ c) (hg : 0 ≤ g)
    (hg1 : g ≤ 1) (hgh : g ≤ h) :
    |b*g-c*h| + (b*g-c*h) ≤ |b-c| + (b-c) := by
  have e : b*g-c*h ≤ (b-c)*g := by
    linarith only [mul_le_mul_of_nonneg_left hgh hc]
  rcases le_total b c with hbc | hbc
  · have t := e.trans (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hbc) hg)
    rw [abs_of_nonpos t, abs_of_nonpos (sub_nonpos.mpr hbc)]
    linarith
  · have t := e.trans (mul_le_of_le_one_right (sub_nonneg.mpr hbc) hg1)
    rw [abs_of_nonneg (sub_nonneg.mpr hbc)]
    rcases le_total (b*g-c*h) 0 with s|s
    · rw [abs_of_nonpos s]
      linarith
    · rw [abs_of_nonneg s]
      linarith

/-- Adjacent differences, including both outer zero masses.
    The multiplier can alternate on every step. -/
theorem leaf {ι : Type*} (s : Finset ι) (b c g h f : ι → ℝ)
    (hc : ∀ i ∈ s, 0 ≤ c i) (hg : ∀ i ∈ s, 0 ≤ g i)
    (hg1 : ∀ i ∈ s, g i ≤ 1) (hgh : ∀ i ∈ s, g i ≤ h i)
    (hf : ∀ i ∈ s, |f i| ≤ 1)
    (base : ∑ i ∈ s, (b i - c i) = 0)
    (tilt : ∑ i ∈ s, (b i*g i - c i*h i) = 0) :
    |∑ i ∈ s, f i * (b i*g i - c i*h i)| ≤ ∑ i ∈ s, |b i-c i| := by
  have q := sum_le_sum (s := s) (fun i hi =>
      drop (b i) (c i) (g i) (h i) (hc i hi) (hg i hi) (hg1 i hi) (hgh i hi))
  rw [sum_add_distrib, sum_add_distrib, base, tilt, add_zero, add_zero] at q
  refine (abs_sum_le_sum_abs _ _).trans (le_trans ?_ q)
  apply sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_of_le_one_left (abs_nonneg _) (hf i hi)

/-- Restore an arbitrary multiplier on the off-coordinate count.
    Pairing takes place before conditioning on a leaf. -/
theorem pair (p y z a : ℝ) :
    p*(y*a*(1-p)) + (1-p)*(z*a*(0-p)) = p*(1-p)*(a*(y-z)) := by
  ring

/-- Turning a bound on selected negative changes into full variation.
    The lower bound on an integrated binomial weight is 1/2 here. -/
theorem variation {ι : Type*} (s : Finset ι) (δ w : ι → ℝ) (R : ℝ)
    (hw : ∀ i ∈ s, 1/2 ≤ w i) (ht : ∑ i ∈ s, δ i ≤ 1)
    (hn : ∑ i ∈ s, w i * max (-δ i) 0 ≤ R) :
    ∑ i ∈ s, |δ i| ≤ 1 + 4*R := by
  have aux : ∀ i ∈ s, |δ i| ≤ δ i + 4 * (w i * max (-δ i) 0) := by
    intro i hi
    have t := mul_le_mul_of_nonneg_right (hw i hi) (le_max_right (-δ i) 0)
    rcases le_total (δ i) 0 with h|h
    · rw [abs_of_nonpos h]
      linarith only [t, le_max_left (-δ i) (0:ℝ)]
    · rw [abs_of_nonneg h]
      linarith only [t, le_max_right (-δ i) (0:ℝ)]
  refine le_trans (sum_le_sum aux) ?_
  rw [sum_add_distrib, ← mul_sum]
  linarith

#print axioms drop
#print axioms leaf
#print axioms pair
#print axioms variation

end SliceVariation
