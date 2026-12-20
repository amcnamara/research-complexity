import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TimingErasure

/-- The lower bound depends on the deficit plus requested gain z.
    The inequalities on r and R express the scaled no-message erasure test. -/
theorem converse (m δ R r L z t : ℝ)
    (hm : 1 ≤ m) (hd : 0 < δ) (hz : δ ≤ z)
    (hR : δ ≤ 2 * R) (hL : 0 ≤ L)
    (mix : δ*r ≤ 4*m*z*R)
    (back : t^2 ≤ L*r) (score : z ≤ L + 2*t) :
    δ^2 ≤ 64*m*L*R := by
  have hp : 0 ≤ R := by linarith
  by_cases large : z ≤ 2*L
  · have h := mul_le_mul (hz.trans large) hR hd.le (by linarith : 0 ≤ 2*L)
    nlinarith [mul_nonneg (sub_nonneg.mpr hm) (mul_nonneg hL hp),
      mul_nonneg hL hp]
  · have h : z ≤ 4*t := by linarith
    have aux : z^2 ≤ 16 * (L*r) := by
      nlinarith [mul_nonneg (show 0 ≤ 4*t-z by linarith) (show 0 ≤ 4*t+z by linarith)]
    have a : z*(δ*z) ≤ z*(64*m*L*R) := by
      nlinarith [mul_le_mul_of_nonneg_left mix hL,
        mul_le_mul_of_nonneg_left aux hd.le]
    have b := le_of_mul_le_mul_left a (hd.trans_le hz)
    nlinarith

/-- If the erased mass is r, use an activation t with
    t(1−t) = (δ/r)^2. The unconditional active mass is rt. -/
theorem probe (δ r t R : ℝ) (hr : 0 < r)
    (hR : R ≤ 2*r) (ht : 0 ≤ t) (small : t ≤ 1/2)
    (matchGain : r^2*t*(1-t) = δ^2) :
    R*(r*t) ≤ 4*δ^2 := by
  have h := mul_le_mul_of_nonneg_right hR (mul_nonneg hr.le ht)
  nlinarith [mul_nonneg (mul_nonneg (sq_nonneg r) ht)
    (show 0 ≤ 1-2*t by linarith)]

#print axioms converse
#print axioms probe
end TimingErasure
