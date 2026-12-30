import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OverlappingColumns

/-- The new unshifted lattice answer has absolute error at most twice the step. -/
theorem rounding (l z θ η μ : ℝ) (ht : 0 ≤ θ) (ht' : θ ≤ η)
    (hm : 0 ≤ μ) (lo : z + μ ≤ l - θ) (hi : l - θ ≤ z + η - μ) :
    |l - z| ≤ 2*η := by
  rw [abs_le]
  constructor <;> linarith

/-- One side of the small derivative interval, orienting the
line in the direction of increase of the interpolated square. -/
theorem slope (M a B s d : ℝ) (hm : 0 ≤ M)
    (scale : M*a = 4*(B+1)) (ht : a ≤ s)
    (err : |d - 2*s| ≤ a/2) :
    6*(B+1) ≤ M*d := by
  have h : 3*a/2 ≤ d := by linarith [(abs_le.mp err).1]
  linarith [mul_le_mul_of_nonneg_left h hm]

/-- On one monotone piece two preimages of the same bad interval
must be within two margins. Coordinates are oriented by the sweep. -/
theorem badPiece (x y l r u v b μ : ℝ)
    (hl : r - l ≤ (v-u) - (y-x))
    (left : u - l ≥ b - μ) (right : v - r ≤ b + μ) :
    y - x ≤ 2*μ := by linarith

/-- Loss in the central interval plus the union of the other pieces. -/
theorem lengthBudget (ε ρ len a total : ℝ) (he : 0 ≤ ε) (hr : 0 ≤ ρ)
    (hs : ρ ≤ len) (ha : a = ε*ρ/8) (hb : total ≤ ε*ρ/2) :
    2*a + total ≤ ε*len := by
  linarith [mul_le_mul_of_nonneg_left hs he, mul_nonneg he hr]

#print axioms rounding
#print axioms slope
#print axioms badPiece
#print axioms lengthBudget

end OverlappingColumns
