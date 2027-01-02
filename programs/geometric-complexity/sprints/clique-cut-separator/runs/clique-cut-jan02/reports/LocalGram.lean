import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalGram

/-- Young's inequality on the two orthogonal subspaces.
The second term is the price of the unobserved column component. -/
theorem orthogonal (s t a b : ℝ) :
    2*(s*a+t*b) ≤ s^2+t^2+a^2+b^2 := by
  nlinarith [sq_nonneg (s-a), sq_nonneg (t-b)]

/-- Losing half of the slack allows any finite off-span component. -/
theorem spare (δ g b : ℝ) (hg : g ≤ 1-δ) (hb : b ≤ δ/2) :
    g + b ≤ 1-δ/2 := by linarith

/-- Rounding at both endpoints preserves the scalar and increases its
second moment by at most a quarter of a squared mesh length. -/
theorem adjacent (x z d p : ℝ) (hx : x = z + p*d) :
    (1-p)*z + p*(z+d) = x ∧
    (1-p)*z^2 + p*(z+d)^2 = x^2 + p*(1-p)*d^2 ∧
    p*(1-p)*d^2 ≤ d^2/4 := by
  rw [hx]
  refine ⟨by ring, by ring, ?_⟩
  nlinarith [sq_nonneg ((p-1/2)*d)]

/-- A pair on opposite sides of a fold needs one directed correction. -/
theorem reflect (a b : ℝ) :
    (a - (-b))^2 = (a-b)^2 + 4*a*b := by ring

/-- The two one-sided reserves and squared-distance payment repair the
error at a still positive decrease δ/4 in units of the original shift. -/
theorem repair (δ x y e d : ℝ) (hx : x ≤ 1-δ/4) (hy : y ≤ 1-δ/4)
    (hd : 0 < δ) :
    0 < δ/4 ∧ 0 ≤ 1-δ/4-x ∧ 0 ≤ 1-δ/4-y ∧
    d-1+e + ((1-δ/4-x)+(1-δ/4-y)+(x+y-2*e))/2 = d-δ/4 := by
  exact ⟨by linarith, by linarith, by linarith, by ring⟩

/-- A shared unit second moment prevents a strict norm saving. -/
theorem incompatible (c x y : ℝ) (hc : c < 1)
    (hx : x ≤ c) (hy : y > 1) (he : x = y) : False := by linarith

#print axioms orthogonal
#print axioms spare
#print axioms adjacent
#print axioms reflect
#print axioms repair
#print axioms incompatible
end LocalGram
