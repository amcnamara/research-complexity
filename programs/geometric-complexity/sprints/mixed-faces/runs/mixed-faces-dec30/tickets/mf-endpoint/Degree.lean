import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Endpoint
open Finset

/-- A single noncancelling position. A is the weight on good drops. -/
theorem mass (A r : ℝ) (hl : 3/4*(1-A) ≤ r) (hu : r ≤ 1/2) :
    1/3 ≤ A := by linarith

/-- Dividing the expected drop by the expected number of deletions.
The upper bound comes from 1+h/2 ≤ (3/2)h when h is nonzero. -/
theorem quotient (P a ratio t : ℝ) (ht : 0 < t)
    (he : P - a = t*ratio) (hl : -t ≤ P-a) (hu : P-a ≤ 3*t/2) :
    -1 ≤ ratio ∧ ratio ≤ 3/2 := by
  constructor
  · apply le_of_mul_le_mul_left _ ht
    linarith
  · apply le_of_mul_le_mul_left _ ht
    linarith

/-- At expected deletion count eight, positivity and the slope at zero
force a long enough interval for a bounded derivative. -/
theorem markovStep (s a q₀ q₈ K : ℝ) (hs : 0 < s)
    (h0 : q₀ ≤ -a/4) (he : 0 ≤ a+8*q₈)
    (hM : q₈ - q₀ ≤ 3*K*(8/s)) : a*s ≤ 192*K := by
  have h : a/8 ≤ 3*K*(8/s) := by linarith
  rw [← mul_div_assoc] at h
  have h2 := (le_div_iff₀ hs).mp h
  linarith

theorem sumCost {ι : Type*} (s : Finset ι) (a n k : ι → ℝ) (m : ℝ)
    (hp : ∀ i ∈ s, a i * n i ≤ 192 * (k i)^2)
    (hc : m / 3 ≤ ∑ i ∈ s, a i * n i) :
    m ≤ 576 * ∑ i ∈ s, (k i)^2 := by
  have h := sum_le_sum hp
  rw [← mul_sum] at h
  linarith

/-- Difference induction for Chebyshev polynomials at 1+w. -/
theorem chebyshevStep (u v w r : ℝ) (hu : 1 ≤ u) (hw : 0 ≤ w)
    (hd : (2*r-1)*w ≤ u-v) :
    (2*(r+1)-1)*w ≤ (2*(1+w)*u-v)-u := by
  nlinarith only [hd, mul_nonneg (sub_nonneg.mpr hu) hw]

theorem block (z f : ℝ) (hz : z = 0 ∨ z = 1)
    (h : (z = 0 ∧ f = 1) ∨ (0 ≤ f ∧ f ≤ 1/2)) :
    0 ≤ 2*(1-f)-z ∧ 2*f + (2*(1-f)-z) = 2-z := by
  constructor
  · rcases h with ⟨h1,h2⟩ | ⟨_,h2⟩
    · linarith
    · rcases hz with hz | hz <;> linarith
  · ring

#print axioms mass
#print axioms quotient
#print axioms markovStep
#print axioms sumCost
#print axioms chebyshevStep
#print axioms block

end Endpoint
