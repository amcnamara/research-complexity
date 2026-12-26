import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountPlane

/-- The perpendicular coordinate on a two-class slice of the unit circle. -/
theorem transverse {a b x y r : ℝ}
    (parts : a^2 + b^2 = 1) (sphere : x^2 + y^2 = 1) (plane : a*x + b*y = r) :
    (b*x - a*y)^2 = 1-r^2 ∧ x = r*a + (b*x-a*y)*b ∧ y = r*b - (b*x-a*y)*a := by
  subst r
  constructor
  · linarith only [congrArg (fun t => t * (x^2+y^2)) parts, sphere]
  constructor
  · linarith only [congrArg (fun t => t*x) parts]
  · linarith only [congrArg (fun t => t*y) parts]

/-- Zero mean on the nontrivial two point support forces equal weights. -/
theorem balance {s p : ℝ} (nz : s ≠ 0) (mean : p*s + (1-p)*(-s) = 0) :
    p = 1/2 := by
  have h : (2*p - 1)*s = 0 := by linarith only [mean]
  have := (mul_eq_zero.mp h).resolve_right nz
  linarith

/-- If both orientations occur, nonnegativity forces the threshold. -/
theorem two_classes {a b r s : ℝ} (unit : a^2 + b^2 = 1)
    (rad : s^2 = 1-r^2) (x : 0 ≤ r*a - s*b) (y : 0 ≤ r*b - s*a)
    (aa : 0 ≤ a) (bb : 0 ≤ b) (rr : 0 ≤ r) (ss : 0 ≤ s) :
    a^2 ≤ r^2 ∧ b^2 ≤ r^2 := by
  have h : ∀ u v : ℝ, 0 ≤ u → 0 ≤ v → 0 ≤ r*u - s*v → u^2+v^2 = 1 → v^2 ≤ r^2 := by
    intro u v hu hv comp norm
    have sq := mul_nonneg comp (add_nonneg (mul_nonneg rr hu) (mul_nonneg ss hv))
    linarith only [sq, congrArg (fun t => r^2*t) norm, congrArg (fun t => t*v^2) rad]
  exact ⟨h b a bb aa y (by linarith), h a b aa bb x unit⟩

/-- Crossing the level of the quadratic on one simplex edge bounds the
amount of the large coordinate per unit of a smaller coordinate. -/
theorem pair_limit {r p q z : ℝ} (heavy : r < p) (pp : 0 < p) (pq : 0 < q)
    (eligible : p*q*(1+z)^2 ≤ r*(q*z^2+p)) :
    2*q*z ≤ r - q := by
  have h := mul_nonneg (mul_nonneg (sub_nonneg.mpr heavy.le) pq.le) (sq_nonneg z)
  apply le_of_mul_le_mul_left _ pp
  linarith only [h, eligible]

#print axioms transverse
#print axioms balance
#print axioms two_classes
#print axioms pair_limit

end CountPlane
