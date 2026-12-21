import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairDispersion

/-- Equal increments on opposite parities preserve the first moment. -/
theorem same (s b : ℝ) : (s + b)/32 = s/32 + b/32 := by ring

/-- Adding the same cap correction to a higher row in the odd half
and a lower row in the even half strictly separates the variances. -/
theorem separation (s b x y m : ℝ) (hb : 0 < b) (hxy : x < y) :
    let odd := (s + (y+b)^2 - y^2)/32 - m^2
    let even := (s + (x+b)^2 - x^2)/32 - m^2
    odd - even = b*(y-x)/16 ∧ even < odd := by
  dsimp
  constructor
  · ring
  · nlinarith [mul_pos hb (sub_pos.mpr hxy)]

/-- A fixed common padding fraction scales the second-moment gap. -/
theorem pad (s t m f : ℝ) (h : s < t) (hf : 0 < f) :
    f*s - (f*m)^2 < f*t - (f*m)^2 := by
  exact sub_lt_sub_right (mul_lt_mul_of_pos_left h hf) _

#print axioms same
#print axioms separation
#print axioms pad
end PairDispersion
