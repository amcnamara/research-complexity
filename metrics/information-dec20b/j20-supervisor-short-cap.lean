import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace ShortCap

theorem cancel (a b u r s : ℝ) :
    ((a + b*(1+u) + r) + (a + b*(1-u) + s))/2 = a+b+(r+s)/2 := by ring

theorem charge (n t : ℝ) (hn : 1 ≤ n) (ht : 0 ≤ t) (hc : t^2 ≤ n) :
    n*t^5 ≤ t^3*n^2 := by
  have h := mul_le_mul_of_nonneg_left hc (show 0 ≤ n*t^3 by
    have : 0 ≤ n := by linarith
    positivity)
  linarith only [h]

theorem scale (n s t : ℝ) (hs : 0 < s) (ht : 0 < t) :
    (n/s)^2 * (s^3/t^2) = n^2*s/t^2 := by
  field_simp
  ring

#print axioms cancel
#print axioms charge
#print axioms scale
end ShortCap
