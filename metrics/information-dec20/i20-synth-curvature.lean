import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SixCurvature

/-- A scalar conditional denominator is at most five times u. -/
theorem drift (u z : ℝ) (hu : 1 ≤ u) (hz : 0 < z) (upper : z ≤ 5*u) :
    2/5*((u-1)/u) ≤ 2*(u-1)/z := by
  rw [← mul_div_assoc, div_le_div_iff₀ (by linarith : 0 < u) hz]
  linarith [mul_le_mul_of_nonneg_left upper (show 0 ≤ u-1 by linarith)]

/-- One sign has large enough error in slope, or the PSD bound forces
curvature in both signs. -/
theorem direction (l c d A b : ℝ) (hl : 0 < l)
    (psd : c^2 ≤ A*d) :
    l^2 ≤ 4*A*d ∨ l^2 ≤ 4*(b+(c-l))^2 ∨ l^2 ≤ 4*(b-(c-l))^2 := by
  by_cases h : l ≤ 2*c
  · left
    nlinarith
  right
  by_cases hb : 0 ≤ b
  · right
    nlinarith
  left
  nlinarith

/-- The three-point statistic exactly isolates the normal direction. -/
theorem normal (x y f : ℝ)
    (h : (y = 0 ∧ f = -2) ∨
      (y^2 = 1 ∧ x*y = 1 ∧ f = 1/2) ∨ (y^2 = 1 ∧ x*y = -1 ∧ f = 2)) :
    13*y^2 = 8+3*x*y+4*f := by
  rcases h with ⟨rfl,rfl⟩ | ⟨a,b,rfl⟩ | ⟨a,b,rfl⟩ <;> linarith

theorem tilt (x y f c d l : ℝ) (hn : 13*y^2 = 8+3*x*y+4*f)
    (hc : c+3*d/26 = l) :
    c*(x*y)+d*y^2/2 = l*(x*y)+4*d/13+2*d*f/13 := by
  linarith only [congrArg (fun t : ℝ => t*(x*y)) hc,
    congrArg (fun t : ℝ => d*t) hn]

#print axioms drift
#print axioms direction
#print axioms normal
#print axioms tilt
end SixCurvature
