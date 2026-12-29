import Mathlib.Tactic

namespace LiftThree.Guard.Ties

/-- Optimizing the tie separately does not require matching tie masses. -/
theorem imbalance (a b x y z : ℝ) (hx : x ≤ 1) (hy : 0 ≤ y)
    (hz : 0 ≤ z) (hOne : a - b ≤ z) (hTest : a*x - b*y ≤ z) :
    (a-b)/2 + (a+b)/2 * ((x-y)/(2-(x-y))) ≤ z := by
  have h : 0 < 2-(x-y) := by linarith
  rw [← sub_nonneg]
  field_simp
  apply div_nonneg _ (by positivity)
  nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hOne),
    mul_nonneg hz hy]

/-- Equality when paying for the rarer mass uses all of its advantage. -/
theorem tight (b y : ℝ) (hb : 0 ≤ b) (hy : 0 ≤ y) (hy1 : y ≤ 1) :
    max 0 (max (y*b-b) (y*b*1-b*y)) =
    (y*b-b)/2 + (y*b+b)/2 * ((1-y)/(2-(1-y))) := by
  have hyb : y*b-b ≤ 0 := by nlinarith
  have hd : 0 < 2 - (1-y) := by linarith
  rw [show y*b*1-b*y = 0 by ring, max_eq_right hyb, max_self]
  field_simp
  ring

/-- Cancellation in the ratio of adjacent hypergeometric probabilities. -/
theorem adjacent (M j r i : ℝ) :
    (M-r+i-j)*(M+j+1) - (M-j)*(M+j-i+1) =
      (2*i-r)*M - (r-i) - r*j := by ring

/-- The initial imbalance at even central cuts is smaller by a factor M. -/
theorem central (M j r : ℝ) :
    (M-r+r/2-j)*(M+j+1) - (M-j)*(M+j-r/2+1) =
      -r*(j+1/2) := by ring

/-- A test price is selected by the ratio of two averages. -/
theorem select {ι : Type} [Fintype ι] [Nonempty ι]
    (gain charge : ι → ℝ) (q : ℝ)
    (h : q * ∑ i, charge i ≤ ∑ i, gain i) :
    ∃ i, q * charge i ≤ gain i := by
  by_contra! bad
  rw [Finset.mul_sum] at h
  exact (not_lt_of_ge h)
    (Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun i _ => bad i))

#print axioms imbalance
#print axioms tight
#print axioms adjacent
#print axioms central
#print axioms select

end LiftThree.Guard.Ties
