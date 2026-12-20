import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedReadout

/-- Imaginary cancellation away from the real axis forces balanced flows. -/
theorem balanced (p a b : ℝ) (hp : 0 ≤ p) (hq : p ≤ 1) (h : a+b ≤ 1)
    (he : (1-p)*a = p*b) : 4*((1-p)*a) ≤ 1 := by
  have e : (1-p)*a = p*(1-p)*(a+b) := by
    calc
      _ = p*((1-p)*a) + (1-p)*((1-p)*a) := by ring
      _ = p*((1-p)*a) + (1-p)*(p*b) := by rw [← he]
      _ = _ := by ring
  rw [e]
  have h1 := mul_le_mul_of_nonneg_left h (mul_nonneg hp (sub_nonneg.mpr hq))
  nlinarith [sq_nonneg (2*p-1)]

theorem realPart (u x : ℝ) (hu : 4*u ≤ 1) (hx : -1 < x) (hx' : x ≤ 1) :
    0 < 1+2*u*(x-1) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hx')]

/-- Binary reduction in the centered shell recurrence. -/
theorem square (p x : ℝ) (hx : x*x = x) :
    (x-p)^2 = (1-2*p)*(x-p)+p*(1-p) := by nlinarith

/-- Diameter test for a section of the bad set in one coefficient. -/
theorem sectionBound (u v a b s : ℝ)
    (hu : |a*u+b| ≤ s) (hv : |a*v+b| ≤ s) :
    |a| * |u-v| ≤ 2*s := by
  rw [← abs_mul, show a*(u-v) = (a*u+b)-(a*v+b) by ring]
  exact (abs_sub _ _).trans (by linarith)

#print axioms balanced
#print axioms realPart
#print axioms square
#print axioms sectionBound

end FixedReadout
