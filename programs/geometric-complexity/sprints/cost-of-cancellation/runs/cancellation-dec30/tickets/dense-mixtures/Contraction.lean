import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace DenseMixtures

/-- A misordered pair in (30) has to spend estimation error. -/
theorem misplaced (r x y d e u v : ℝ) (order : x ≤ y)
    (outside : |x - (r + d)| ≤ u + d/4)
    (inside : |y - (r - e)| ≤ v + e/4) :
    3/4*(d + e) ≤ u + v := by
  linarith [(abs_le.mp outside).1, (abs_le.mp inside).2]

/-- Combining (29) on one shore with the small-gap test in (31).
Here w is the product of the two cardinalities. -/
theorem payShore (w left right δ : ℝ) (hw : 0 ≤ w) (hd : δ ≤ 1/128)
    (cut : (1-δ)*w ≤ left + right) (small : left ≤ w/4) :
    w ≤ 2*right := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) hw]

/-- When the gap is large, even a change of two omitted prefixes
fits under the allowance in (31). -/
theorem largeGap (δ d l : ℝ) (hd : δ ≤ 1/128) (hl : 0 ≤ l)
    (h : l/4 ≤ d) (hn : 0 ≤ δ) :
    max (2*δ*l - (1/4-5*δ/2)*d) 0 = 0 := by
  apply max_eq_right
  nlinarith [mul_le_mul_of_nonneg_left (show l ≤ 4*d by linarith) hn,
    mul_le_mul_of_nonneg_right hd (show 0 ≤ d by linarith)]

/-- The two estimates use opposite-side errors as well as their own. -/
theorem contraction (δ l r x y p q η : ℝ) (hd : δ ≤ 1/128)
    (hl : 0 ≤ l) (hr : 0 ≤ r)
    (left : x ≤ p*η + 2*δ*l + 16*δ/3*r)
    (right : y ≤ q*η + 2*δ*r + 16*δ/3*l) :
    x + y ≤ (l + r)/8 + (p+q)*η := by
  nlinarith [mul_le_mul_of_nonneg_right hd hl, mul_le_mul_of_nonneg_right hd hr]

#print axioms misplaced
#print axioms payShore
#print axioms largeGap
#print axioms contraction

end DenseMixtures
