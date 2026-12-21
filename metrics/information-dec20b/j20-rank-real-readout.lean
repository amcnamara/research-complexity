import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RealReadout

/-- The sine of the difference in the rational half-angle chart. -/
theorem difference (s t : ℝ) :
    2*s*(1-t^2) - (1-s^2)*(2*t) = 2*(s-t)*(1+s*t) := by ring

/-- In (3), c is the cosine of the sum of all four angles,
    p the product of the cosines of the differences, d the
    product of their sines. -/
theorem distinguish (c p d : ℝ) (hc : c ≠ 0) (hd : d ≠ 0) :
    (c*(p-d)-(p+d)*c)/(c*((p-d)-(p+d))) = 1 ∧
    (c*(p+d)-(p+d)*c)/(c*((p-d)-(p+d))) = 0 := by
  constructor
  · have h : (p-d)-(p+d) ≠ 0 := by
      intro hz
      apply hd
      linarith
    apply (div_eq_iff (mul_ne_zero hc h)).mpr
    ring
  · rw [mul_comm c (p+d), sub_self, zero_div]

/-- For a complement pair with off-diagonal entries u,v, complex
    coordinates can be treated separately. An arbitrary bit flip
    mixture gives the same X expectation. -/
theorem coherent (p u v : ℝ) :
    p*u+(1-p)*v + (p*v+(1-p)*u) = u+v := by ring

/-- Both diagonal branches of the same channel. -/
theorem diagonal (p a b s t : ℝ) :
    s*(p*a+(1-p)*b) + t*(p*b+(1-p)*a) =
      a*(s*p+t*(1-p)) + b*(s*(1-p)+t*p) := by ring

/-- A 2 by 2 block of the sum of projectors onto opposite tag
    directions. This uses real measurements only. -/
theorem tag (a b : ℝ) (h : a^2+b^2=1) :
    (1+(a^2-b^2))/2 = a^2 ∧ (1-(a^2-b^2))/2 = b^2 := by
  constructor <;> linarith

#print axioms difference
#print axioms distinguish
#print axioms coherent
#print axioms diagonal
#print axioms tag
end RealReadout
