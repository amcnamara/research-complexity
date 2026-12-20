import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LinearRepair

/-- Ratio range once the signed split has a single positive budget. -/
theorem ratio (f b u v : ℝ) (hf : 0 ≤ f) (hu : 0 ≤ u)
    (hv : 0 ≤ v) (hb : u+v ≤ b) :
    let t := f+2*b+u+v
    t/3 ≤ f+2*b+u-v ∧ f+2*b+u-v ≤ t := by
  dsimp
  constructor <;> linarith

/-- Each diagonal discrepancy needs mass in the common envelope. -/
theorem diagonal (x y c b : ℝ) (h : |x-c| ≤ b) (k : |y-c| ≤ b) :
    x-y ≤ 2*b := by
  linarith [(abs_le.mp h).2, (abs_le.mp k).1]

#print axioms ratio
#print axioms diagonal
end LinearRepair
