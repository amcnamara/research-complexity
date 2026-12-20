import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace GraphReview

/-- Apply at a row attaining the largest squared norm R. The
fourth-moment overlap coefficient is k, and column norms are at
most one. For the symmetric case replace k by k*R. -/
theorem rowCap (R k d ell H : ℝ) (hr : 0 < R) (he : 0 ≤ ell)
    (ed : ell ≤ d) (h : R^2 ≤ ell*(R+H)) (hk : H ≤ 2*R^2 + k*R) :
    (1-2*d)*R ≤ (1+k)*d := by
  have hpos : 0 ≤ R+H := by
    by_contra! hneg
    linarith only [mul_nonpos_of_nonneg_of_nonpos he hneg.le, h, sq_pos_of_pos hr]
  apply le_of_mul_le_mul_left _ hr
  linarith only [h,mul_le_mul_of_nonneg_right ed hpos,
    mul_le_mul_of_nonneg_left hk (he.trans ed)]

/-- Lattice residuals at a zero and a two in a fresh difference
coordinate, with probabilities one half and one quarter. -/
theorem separated (a b gap : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hg : 0 ≤ gap)
    (h : gap ≤ a + b) : gap^2/8 ≤ a^2/2 + b^2/4 := by
  linarith only [sq_nonneg a, sq_nonneg (a-b),
    mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ a+b+gap by linarith)]

/-- The two nonnegative terms in the dual score certificate. -/
theorem certificate (p energy correction cap : ℝ) (h : p-energy/2 ≤ cap)
    (hdual : correction = p-energy) :
    correction + energy/2 ≤ cap := by
  linarith

#print axioms rowCap
#print axioms separated
#print axioms certificate
end GraphReview
