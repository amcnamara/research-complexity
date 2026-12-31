import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointSupport

/-- At every step the chosen current price is the new elementary price plus
a multiple of the preceding reference row and positive ancestor terms.
The weights in the expansion are differences of consecutive scaled weights. -/
theorem unroll (a b θ f p : ℝ) :
    a*p+b*f = (a-θ*b)*p+b*(f+θ*p) := by ring

/-- The predecessor reference multiplier is carried with a unit lower bound
through a tagged slot, assuming the indicated ratio and positive minima. -/
theorem paid (a b θ R β γ c δ j : ℝ)
    (hb : 1 ≤ b) (hR : 0 ≤ R) (hβ : 0 ≤ β)
    (hg : 0 ≤ γ) (hc : 0 ≤ c) (hδ : δ*j ≤ c/2)
    (ratio : (θ+R)*b ≤ a) (reserve : 1 ≤ R*β*(γ*(c/2))) :
    1 ≤ (a-θ*b)*β*(γ*(c-δ*j)) := by
  have scale : R ≤ a-θ*b := by nlinarith [mul_le_mul_of_nonneg_left hb hR]
  exact reserve.trans (mul_le_mul (mul_le_mul_of_nonneg_right scale hβ)
    (mul_le_mul_of_nonneg_left (by linarith) hg)
    (mul_nonneg hg (by linarith))
    (mul_nonneg (hR.trans scale) hβ))

/-- A zero average residual fixes every component on a grid. -/
theorem zeroComponent (u total : ℝ) (hu : 0 ≤ u) (h : u ≤ total)
    (hz : total = 0) : u = 0 := by linarith

/-- With the old endpoint slack fixed, the residual contains exactly the
opposite mixed contribution of the retained slot. -/
theorem balance (x a b c d : ℝ) :
    (x-a) - (x-b) - (x-c) + (x-d) = -(a-b-c+d) := by ring

/-- For a mismatching segment position the uniform scale produces a
non-negligible fraction of its old slack. -/
theorem guard (G γ c δ j : ℝ)
    (hg : 0 ≤ γ) (hc : G/2 ≤ c) (hδ : δ*j ≤ c/2) :
    γ*(G/4) ≤ γ*(c-δ*j) := by
  exact mul_le_mul_of_nonneg_left (by linarith) hg

end JointSupport
#print axioms JointSupport.unroll
#print axioms JointSupport.paid
#print axioms JointSupport.zeroComponent
#print axioms JointSupport.balance
#print axioms JointSupport.guard
