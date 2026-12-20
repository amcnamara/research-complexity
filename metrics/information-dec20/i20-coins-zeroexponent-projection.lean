import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountProjection

/-- The conditional variance cross term vanishes by the two centerings.
After averaging over rows, l is the residual phase variance. -/
theorem phase {t v l cross : ℝ} (hl : 0 ≤ l) (hc : cross = 0) :
    t^2*v ≤ l + 2*t*cross + t^2*v := by rw [hc]; linarith

/-- Orthogonality makes the projected variance minimal. -/
theorem residual {total v dist dot : ℝ} (e : total = v + 2*dot + dist)
    (hd : 0 ≤ dist) (h : dot = 0) : v ≤ total := by linarith

/-- Variance of the independent Gaussian for a scalar projection. -/
theorem reserve {s g r : ℝ} (hs : 0 < s) (hg : g ≤ s) (hr : 0 < r) :
    0 < (1+2*r)*s-g := by nlinarith

/-- Difference of squared moduli for a two-neighbor row. -/
theorem neighbors (a b c : ℝ) :
    (a+b)^2 - (a^2+b^2+2*a*b*c) = 2*a*b*(1-c) := by ring

#print axioms phase
#print axioms residual
#print axioms reserve
#print axioms neighbors
end CountProjection
