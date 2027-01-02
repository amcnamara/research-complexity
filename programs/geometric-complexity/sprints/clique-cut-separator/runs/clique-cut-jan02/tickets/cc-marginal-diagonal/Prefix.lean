import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ProductPrefix

/-- Two consecutive integer roots for the conditional union estimate. -/
theorem hits (j : ℕ) : (0 : ℝ) ≤ ((j:ℝ)-2)*((j:ℝ)-3) := by
  by_cases h : j ≤ 2
  · have h' : (j:ℝ) ≤ 2 := by exact_mod_cast h
    exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
  · have h' : (3 : ℝ) ≤ j := by exact_mod_cast (show 3 ≤ j by omega)
    exact mul_nonneg (by linarith) (by linarith)

/-- Cost of a single exchange, in units of the product factor. -/
theorem exchange (x y e d : ℝ) (h : x < y)
    (hs : 0 ≤ x*(d+(1-e)*x)+y*(e*y-d)-x*y) :
    d+(1-e)*x ≤ e*y := by
  have r : 0 ≤ (y-x)*(e*y-d-(1-e)*x) := by linarith
  have := nonneg_of_mul_nonneg_right r (sub_pos.mpr h)
  linarith

/-- The second union bound on U plus the omitted label. -/
theorem advantage (p a b z f : ℝ) :
    2*(2*p+a+z-b)-(p+z)-3*(f+a+p) = z-a-2*b-3*f := by ring

/-- After the first skip, z is the mass product, t the skipped factor. -/
theorem spare (z t a b : ℝ) (ht : 0 < t) (hz : 7*t^2 ≤ 8*z)
    (ha : 8*a ≤ z) (hb : 8*b ≤ t^2 + z) :
    t^2/8 < z-a-2*b := by
  nlinarith [sq_pos_of_pos ht]

/-- Loss from taking the better of two adjacent prefixes. -/
theorem chord (l u s w : ℝ) (hd : u-l ≤ w) (hl : l ≤ s) (hu : s ≤ u) :
    (s-l)*(u-s)/2 ≤ w^2/8 := by
  have hm : 0 ≤ (w-(u-l))*(w+(u-l)) := mul_nonneg (by linarith) (by linarith)
  nlinarith [sq_nonneg (2*s-l-u)]

#print axioms hits
#print axioms exchange
#print axioms advantage
#print axioms spare
#print axioms chord

end ProductPrefix
