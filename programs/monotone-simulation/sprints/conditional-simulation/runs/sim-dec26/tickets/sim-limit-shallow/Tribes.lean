import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShallowTribes

/-- k is the number of true blocks. Adding this helper charges all
    block successes, with the first already paid by the OR bit. -/
theorem countCorrection (k : ℕ) :
    (if 0 < k then 1 else 0) + (k - 1) = k := by
  cases k with
  | zero => rfl
  | succ j => simp [Nat.add_comm]

/-- Splitting the independent sample by the matching event. -/
theorem collisionCorrection (m rho cond joint prod : ℝ) (h : rho ≠ 0)
    (split : prod = rho * cond + joint) :
    m * cond + m / rho * joint = m / rho * prod := by
  rw [split, mul_add, ← mul_assoc, div_mul_cancel₀ m h]

/-- Normalized one-edge increments persist with an increasing helper. -/
theorem obstruction (g0 g1 a0 a1 lo : ℝ)
    (rise : lo ≤ g1 - g0) (mono : a0 ≤ a1) :
    lo ≤ (g1 + a1) - (g0 + a0) := by
  linarith

/-- The second-order collision coefficient in the alternating sum. -/
theorem collisionWeight (r j : ℝ) :
    (r*j)*(r*j-1)/2 = r*(r-1)/2*j + r^2/2*(j*(j-1)) := by
  ring

#print axioms countCorrection
#print axioms collisionCorrection
#print axioms obstruction
#print axioms collisionWeight

end ShallowTribes
