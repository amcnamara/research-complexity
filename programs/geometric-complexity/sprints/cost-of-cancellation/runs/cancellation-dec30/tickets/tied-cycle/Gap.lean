import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic

namespace TiedCycle

/-- Unrounded three-sample identity. The two readings at the middle
are u,v, and their increments per step are a,b. -/
theorem curvature {u v a b L : ℝ}
    (hm : u-a ≠ 0) (h0 : u ≠ 0) (hp : u+a ≠ 0) :
    L^2*(v-b)^2/(u-a) + L^2*(v+b)^2/(u+a) - 2*(L^2*v^2/u) =
      2*L^2*(u*b-v*a)^2 / ((u-a)*u*(u+a)) := by
  field_simp
  ring

/-- E0, E1, E2 are the real parabola values before rounding and
P0, P1, P2 the respective sampled supports. -/
theorem rounded {A E0 E1 E2 P0 P1 P2 : ℝ}
    (curve : 32*A ≤ E0 + E2 - 2*E1)
    (l : E0 - A/4 ≤ P0) (m : P1 ≤ E1) (r : E2 - A/4 ≤ P2)
    (hA : 1 ≤ A) : 31*A ≤ P0 + P2 - 2*P1 := by
  linarith

/-- A scaled second difference after subtracting a residual support.
Z includes any other convex summands, F is the residual defect after
dropping a linear functional, and X approximates the removed support. -/
theorem mustBend {A B Z0 Z1 Z2 F0 F1 F2 X0 X1 X2 : ℝ}
    (hA : 1 ≤ A) (hB : 4 < B)
    (curve : B*(31*A) ≤ Z0 + Z2 - 2*Z1)
    (l : F0 ≤ B*15) (m : 0 ≤ F1) (r : F2 ≤ B*15)
    (xl : Z0 - F0 ≤ X0 + 1) (xm : X1 ≤ Z1 - F1 + 1)
    (xr : Z2 - F2 ≤ X2 + 1) : 2*X1 < X0 + X2 := by
  have h : B ≤ B*A := by nlinarith
  linarith

/-- Projective degeneracy at opposite rays is handled by testing z and
z+w. The first two hypotheses are instances of support subadditivity. -/
theorem width {z w negw zw twice : ℝ}
    (l : zw ≤ z+w) (m : 2*z ≤ twice+negw) (r : 15 ≤ z+zw-twice) :
    15 ≤ w+negw := by
  linarith

theorem midpoint {x y z X Y Z : ℝ} (h : 2*z + 15 ≤ x + y)
    (hx : x ≤ X+1) (hy : y ≤ Y+1) (hz : Z ≤ z+1) : X + Y ≠ 2*Z := by
  intro heq
  linarith

#print axioms curvature
#print axioms rounded
#print axioms mustBend
#print axioms width
#print axioms midpoint
end TiedCycle
