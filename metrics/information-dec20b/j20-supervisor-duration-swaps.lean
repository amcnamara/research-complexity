import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace DurationSwaps

theorem split (s t a b : ℝ) :
    s*a^2 - t*b^2 = (s-t)*a*b + (s*a+t*b)*(a-b) := by ring

theorem absorb (x h y : ℝ) (hx : 0 ≤ x) (hh : 0 ≤ h)
    (q : 2*x ≤ 1+2*y) (r : y^2 ≤ x*h) : x ≤ 1+h := by
  have z : 2*y ≤ x+h := by
    by_contra! hc
    nlinarith [sq_nonneg (x-h), mul_pos (sub_pos.mpr hc)
      (show 0 < 2*y+(x+h) by linarith)]
  linarith

#print axioms split
#print axioms absorb
end DurationSwaps
