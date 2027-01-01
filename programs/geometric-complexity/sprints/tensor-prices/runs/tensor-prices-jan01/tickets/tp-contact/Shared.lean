import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactShared

/-- Extending one shared factor. d is the dilated deficit. -/
theorem combine (m d v t e : ℝ)
    (he : e ≤ 1) (ht : t ≤ d)
    (hv : v ≤ m + e*d) : v + (1-e)*t ≤ m + d := by
  linarith [mul_le_mul_of_nonneg_left ht (sub_nonneg.mpr he)]

/-- The word and deficit totals may both overpay. -/
theorem excess (m d v t e : ℝ)
    (hm : 0 ≤ m) (he : 0 ≤ e) (hes : e ≤ 1) (ht : d ≤ t)
    (hv : m - v ≤ e*d) :
    (1-2*e)*(m+d) ≤ v + (1-e)*t := by
  linarith [mul_le_mul_of_nonneg_left ht (sub_nonneg.mpr hes), mul_nonneg he hm]

/-- Scaling up amounts to adding a nonnegative multiple of the zero column. -/
theorem dilate (m d x z z' h : ℝ) (hp : 0 ≤ h)
    (hs : x ≤ m + d) (hz : z ≤ d) (hh : z' = (1+h)*d) :
    x + h*z ≤ m + z' := by
  linarith [mul_le_mul_of_nonneg_left hz hp]

/-- Convex interpolation of scale factors dominates the reciprocal at one.
The endpoint scales are a and b, with interpolation weights w and 1-w. -/
theorem reciprocal (a b w : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hw : 0 ≤ w) (hw' : w ≤ 1) (center : w*a+(1-w)*b=1) :
    1 ≤ w/a+(1-w)/b := by
  have aux (s : ℝ) (hs : 0 < s) : 2-s ≤ 1/s := by
    apply (le_div_iff₀ hs).2
    nlinarith [sq_nonneg (1-s)]
  have l := mul_le_mul_of_nonneg_left (aux a ha) hw
  have r := mul_le_mul_of_nonneg_left (aux b hb) (sub_nonneg.mpr hw')
  rw [← mul_one_div w a, ← mul_one_div (1-w) b]
  linarith

/-- Two positive rows, scaled to 1 and t. The two normalized distinguished
entries for one outside column have upper bounds x and y respectively. -/
theorem pairBill (p t x y : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
    (ht : t ≤ 1) (hx : x ≤ 1) (htx : t*x ≤ p) (hy : y ≤ p*t) :
    x+y ≤ 1+p^2 := by
  by_cases h : t ≤ p
  · nlinarith [mul_le_mul_of_nonneg_left h hp]
  · have a := mul_le_mul_of_nonneg_right hp' (sub_nonneg.mpr (le_of_not_ge h))
    have b := mul_le_mul_of_nonneg_right ht (sub_nonneg.mpr hx)
    nlinarith

/-- Exact equality at an off-diagonal row other than the private word's row.
The two orientations containing that row and the private row each pay L. -/
theorem otherRow (p L w v : ℝ) (hw : 2*(1+p^2)*w=1)
    (hv : (1+p)*v=2*L*p^2) : w*(2*L+(1+p)*v)=L := by
  rw [hv]
  linarith [congrArg (fun z => L*z) hw]

#print axioms combine
#print axioms excess
#print axioms dilate
#print axioms reciprocal
#print axioms pairBill
#print axioms otherRow

end ContactShared
