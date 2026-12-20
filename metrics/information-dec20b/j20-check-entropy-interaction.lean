import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace EntropyInteractionCheck

/-- Triangular window on even frequencies in the central band. -/
theorem window (k j : ℝ) (hk : 0 < k) (hl : 3*k ≤ j) (hu : j ≤ 5*k) :
    1/2 ≤ 1-|j-4*k|/(2*k) := by
  have hb : |j-4*k| ≤ k := abs_le.mpr ⟨by linarith, by linarith⟩
  have hs : |j-4*k|/(2*k) ≤ 1/2 := by
    rw [div_le_iff₀ (by positivity)]
    linarith
  linarith

/-- At p=0 the large-branch correction reaches the stated remainder. -/
theorem zeroCell (r : ℝ) : r - r/2 - r/6 = r/3 := by ring

/-- Term in the fresh product variance bound after exposing the first factor. -/
theorem cubic (v x : ℝ) (hv : 0 ≤ v) (hx : 0 ≤ x) :
    (x+v)^3-x^3 ≤ 3*v*(x+v)^2 := by
  have a : 0 ≤ v^2*(3*x+2*v) := by positivity
  nlinarith

end EntropyInteractionCheck
#print axioms EntropyInteractionCheck.window
#print axioms EntropyInteractionCheck.zeroCell
#print axioms EntropyInteractionCheck.cubic
