import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CheckCappedGraph

/-- j is the positive magnitude of the internal coupling. w is the signed
within-pair error after aligning the two signs. -/
theorem diagonal {h1 h2 w j : ℝ} (psd : 2*(j+w) ≤ h1+h2) :
    max 0 (j - (h1+h2+2*j)/4) - w/2 ≤ |w| := by
  rcases le_total (j - (h1+h2+2*j)/4) 0 with h | h
  · rw [max_eq_left h]
    linarith [neg_le_abs w, abs_nonneg w]
  · rw [max_eq_right h]
    linarith [neg_le_abs w]

theorem average {a x y z t : ℝ}
    (hx : |x| ≤ a) (hy : |y| ≤ a) (hz : |z| ≤ a) (ht : |t| ≤ a) :
    |(x+y+z+t)/4| ≤ a := by
  rw [abs_le] at *
  constructor <;> linarith

#print axioms diagonal
#print axioms average
end CheckCappedGraph
