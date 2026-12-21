import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PresetBitReview

/-- The same two-dimensional translation works even for identical arguments. -/
theorem translation (u s x y t e : ℝ) :
    u+s*(x+y*t+e*(1-2*t))=u+s*((x+e)+(y-2*e)*t) := by ring

/-- The power of the radius in the dilated primitive is untouched by a positive scaling. -/
theorem ray (r a : ℝ) (d : ℕ) :
    (r/a)^d = r^d * (a^d)⁻¹ := by
  rw [div_pow, div_eq_mul_inv]

/-- Geometric tails of packets outside the tested interval, including derivative bounds. -/
theorem tail (x q err : ℝ) (hq : 0 ≤ q) (hq' : q ≤ 1/2) (hx : 0 ≤ x)
    (h : err ≤ q*x+q*err) : err ≤ 2*q*x := by
  by_cases he : err < 0
  · nlinarith
  · nlinarith

/-- Removing the two extreme event classes still contradicts success. -/
theorem loss (bad err succ margin : ℝ) (hb : bad ≤ 1/20)
    (hm : margin ≤ 1/20) (hs : succ ≥ 2/3)
    (lo : (1-bad)/2-margin ≤ err)
    (hi : err ≤ 1-succ+1/20) : False := by linarith

#print axioms translation
#print axioms ray
#print axioms tail
#print axioms loss
end PresetBitReview
