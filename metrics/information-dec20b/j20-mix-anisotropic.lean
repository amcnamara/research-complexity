import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeightedBand

/-- Column clipping overhead for one eigenvalue. -/
theorem clip (b t : ℝ) (hb : 0 ≤ b) (ht : 0 ≤ t) :
    b+t ≤ (min b 1+t)*(1+b) := by
  rcases le_total b 1 with h|h
  · rw [min_eq_left h]
    nlinarith
  · rw [min_eq_right h]
    nlinarith

/-- Row-volume inflation after spectral clipping, in cleared denominators.
    t = 1/r, and the new eigenvalue b obeys b ≤ r. -/
theorem inflate (b t : ℝ) (ht : t ≤ 1) (hb : t*b ≤ 1) :
    1+t*(1+b) ≤ 3 := by linarith

/-- Two unequal scales, possibly singular and with arbitrary correlation.
    u,v are squared clipped weights. Both determinants carry the SAME
    Schur complement term. No commutation of B and the weights is assumed. -/
theorem detTwo (b c d u v t : ℝ) (hb : 0 ≤ b) (hd : 0 ≤ d)
    (ht : 0 ≤ t) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hu' : u*t ≤ 1) (hv' : v*t ≤ 1) :
    u*v*((b+t)*(d+t)-c^2) ≤ (1+u*b)*(1+v*d)-u*v*c^2 := by
  have h₁ := mul_le_mul_of_nonneg_left hv' (mul_nonneg hu hb)
  have h₂ := mul_le_mul_of_nonneg_left hu' (mul_nonneg hv hd)
  have h₃ := mul_le_mul_of_nonneg_left hv' (mul_nonneg hu ht)
  linarith

/-- The endpoint test for a sum of errors split in two halves. -/
theorem split (x y a : ℝ) (h : a ≤ |x+y|) :
    a ≤ 2*|x| ∨ a ≤ 2*|y| := by
  by_contra! hc
  linarith [abs_add_le x y]

#print axioms clip
#print axioms inflate
#print axioms detTwo
#print axioms split
end WeightedBand
