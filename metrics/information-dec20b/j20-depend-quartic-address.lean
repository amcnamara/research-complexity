import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace QuarticAddress
open Finset

/-- Time-dependent squared radius compensates the variance of the imaginary shift. -/
theorem movingBall (s u n z g cross : ℝ) (hz : z ≤ (25-s)*n) :
    z + (s-u)*g + cross - (25-u)*n ≤ (s-u)*(g-n) + cross := by
  linarith

/-- Passing from log coefficients to the convolution bound for k times them. -/
theorem coefficient (k a b : ℝ) (hk : 2 ≤ k) (hb : 0 ≤ b)
    (ha : a ≤ b / (k-1)) :
    k*a ≤ 2*b := by
  have h : a*(k-1) ≤ b := (le_div_iff₀ (by linarith : 0 < k-1)).mp ha
  have h' : a ≤ b := by
    apply ha.trans
    apply (div_le_iff₀ (by linarith : 0 < k-1)).mpr
    nlinarith
  linarith

/-- Each pair denotes one gradient product with its power of lambda included. -/
theorem cancellation (N : ℕ) (S : Finset (ℕ × ℕ)) (weight : ℕ × ℕ → ℝ)
    (linear : ℝ)
    (coeff : linear = -(1/2) * ∑ ij ∈ S with ij.1 + ij.2 ≤ N, weight ij) :
    linear + (1/2) * ∑ ij ∈ S, weight ij =
      (1/2) * ∑ ij ∈ S with N < ij.1 + ij.2, weight ij := by
  have h := sum_filter_add_sum_filter_not S (fun ij => ij.1 + ij.2 ≤ N) weight
  simp only [not_le] at h
  linarith

theorem positivePart (base err tail actual : ℝ)
    (hb : 0 < base) (h : |actual - base| ≤ base*err + tail) :
    |actual / base - 1| ≤ err + tail / base := by
  rw [div_sub_one hb.ne', abs_div, abs_of_pos hb]
  apply (div_le_iff₀ hb).mpr
  rw [add_mul, div_mul_cancel₀ _ hb.ne']
  linarith

/-- The factor paid for the new list in the empirical second moment. -/
theorem listBound (M B tv : ℝ) (h : 256*B ≤ M)
    (hm : 0 < M) (var : 4*tv^2 ≤ B/M) : tv ≤ 1/32 := by
  have h' : B/M ≤ 1/256 := (div_le_iff₀ hm).mpr (by linarith)
  nlinarith

#print axioms movingBall
#print axioms coefficient
#print axioms cancellation
#print axioms positivePart
#print axioms listBound

end QuarticAddress
