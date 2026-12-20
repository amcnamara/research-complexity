import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace RectangleOverlap

/-- Use nats for this coupling estimate. The combined variation
distance v is at most the sum of the two marginal distances. -/
theorem marginalRepair {v x y a b d floor : ℝ}
    (hv : 0 ≤ v) (coupled : v ≤ x+y)
    (pinskerX : 2*x^2 ≤ a) (pinskerY : 2*y^2 ≤ b)
    (chi : floor*d ≤ 4*v^2) :
    floor*d ≤ 4*(a+b) := by
  have hh := pow_le_pow_left₀ hv coupled 2
  nlinarith [sq_nonneg (x-y)]

/-- Jensen with separately tilted marginals, followed by the
dimension-free coupling bound. l is the log product of the means. -/
theorem tilt {l a b j k avg : ℝ} (hk : 1 ≤ k)
    (cost : j ≤ k*(a+b)) (lower : avg ≥ l+a+b-j)
    (nonpos : l+a+b ≤ 0) : k*l ≤ avg := by
  nlinarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hk) nonpos]

/-- Adding a refined variable T to W cannot increase the remaining
decoder defect when Z is independent of T given X,J,W. -/
theorem refineCost {original refined joint defect : ℝ}
    (a : joint = refined + defect)
    (b : joint ≤ original)
    (c : 0 ≤ defect) : refined ≤ original := by
  linarith

/-- The two costs can be combined without charging information
about the refinement to the report entropy. -/
theorem charges {r s wire seed h z p v e : ℝ}
    (a : wire ≤ r + e) (b : wire + seed ≤ r+s+e)
    (c : h-p ≤ wire + e) (d : z-v ≤ seed + e) :
    h-p ≤ r + 2*e ∧ h-p+z-v ≤ r+s+3*e := by
  constructor <;> linarith

#print axioms marginalRepair
#print axioms tilt
#print axioms refineCost
#print axioms charges
end RectangleOverlap
