import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ActiveBank

theorem tangent (z r : ℝ) : 2*r*z - r^2 ≤ z^2 := by
  nlinarith [sq_nonneg (r-z)]

theorem witness (z p : ℝ)
    (h : ∀ r : ℝ, 0 ≤ r → 1 + 2*r*z - r^2 ≤ p) (pos : 0 ≤ z) :
    1 + z^2 ≤ p := by
  nlinarith [h z pos]

theorem sampleGap (p n e lower upper : ℝ)
    (hne : 0 ≤ n) (he : 0 ≤ e)
    (margin : 1 + e ≤ p - 2*n)
    (good : 3*p/4 ≤ lower) (bad : upper ≤ 5*n/4 + 1/16) :
    (1+e)/4 ≤ lower - upper := by
  linarith

theorem rounded (b z h : ℝ) (hb : 0 ≤ b) (hz : 0 ≤ z)
    (small : b ≤ 1 + 64*z) (large : 3 + 1024*z^2 ≤ h) :
    b < h ∧ 1 + b^2/8 ≤ h := by
  constructor
  · nlinarith [sq_nonneg (32*z - 1)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr small) (show 0 ≤ 1+64*z+b by linarith),
      sq_nonneg (64*z-1)]

theorem reads (x y q r j : ℕ) (hr : 0 < r) (hj : 0 < j) :
    j ≤ max (y / r) ((x - q) / r) ↔ j*r ≤ y ∨ q+j*r ≤ x := by
  rw [le_max_iff, Nat.le_div_iff_mul_le hr, Nat.le_div_iff_mul_le hr]
  have h := Nat.mul_pos hj hr
  omega

#print axioms tangent
#print axioms witness
#print axioms sampleGap
#print axioms rounded
#print axioms reads
end ActiveBank
