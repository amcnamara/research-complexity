import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TightCoverage

/-- Interpolation about the capacity anchor at reverse price R. -/
theorem anchor (f F G δ l M D : ℝ)
    (hf : (1-l)*F+l*G ≤ f)
    (hg : f-M*δ ≤ G) (h : 0 ≤ l) (hu : l ≤ 1/2)
    (hD : F = f+D) (hd : 0 ≤ D) :
    D ≤ 2*l*M*δ := by
  have := mul_le_mul_of_nonneg_left hg h
  rw [hD] at hf
  nlinarith only [this, hf, mul_le_mul_of_nonneg_right hu hd]

/-- Optimize the reverse reserve bound. -/
theorem reserve (x y t L : ℝ) (he : x=2*L*t)
    (h : x*t ≤ y+L*t^2) : L*t^2 ≤ y := by
  rw [he] at h
  linarith

/-- The convex hull can lose dependence. That only increases conditional cost. -/
theorem cell (A g g' v err b : ℝ) (hn : 0 ≤ A)
    (hg : g' ≤ g+err)
    (hc : (1-g')*A ≤ b-v) (price : err*A ≤ v) :
    (1-g)*A ≤ b := by
  nlinarith only [hc, price, mul_le_mul_of_nonneg_right hg hn]

/-- A fixed fractional gap from the hardest dependence pays for
    mixing a constant signal into the raw scheme. -/
theorem outer (f F C s R b : ℝ)
    (hr : 0 ≤ R) (hs : 0 ≤ s) (hu : 6*s ≤ 1)
    (hb : (1-2*s)*R ≤ b) (hf : F ≤ f)
    (margin : 6*s*(C-f) ≤ f-F) :
    (1-3*s)*R ≤ b ∧ (1-3*s)*F+3*s*C ≤ f := by
  constructor
  · nlinarith only [hb, mul_nonneg hr hs]
  · nlinarith only [margin, mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hf)]

#print axioms anchor
#print axioms reserve
#print axioms cell
#print axioms outer
end TightCoverage
