import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AggregatePairing

/-- Anti-invariant two-component block, with a = 120t. -/
def block (d a x y : ℚ) : ℚ × ℚ := ((d-a)*x+a*y, -a*x+(d+a)*y)

theorem determinant (d a : ℚ) : (d-a)*(d+a)-a*(-a) = d^2 := by ring

theorem inverse (d a x y : ℚ) (hd : d ≠ 0) :
    block d a (((d+a)*x-a*y)/d^2) ((a*x+(d-a)*y)/d^2) = (x,y) := by
  unfold block
  apply Prod.ext <;> dsimp <;> field_simp <;> ring

/-- The positive-slope generator uses half of each eigenspace. -/
theorem diagonal (d t : ℚ) :
    -30 * ((1 + (d+120*t)/d^2) / 2) =
      -15 - (15*d+1800*t)/d^2 := by ring

theorem chart (m d v : ℚ) (hm : 4 ≤ m) (hv : 0 ≤ v) (hu : v ≤ m)
    (hd : 900 ≤ d) (hs : 180000*(m+1) ≤ d^2) :
    0 < (15*d+1800*(1+22*v))/d^2 ∧ (15*d+1800*(1+22*v))/d^2 < 1/4 := by
  have h : 0 < d^2 := by linarith
  constructor
  · exact div_pos (by linarith) h
  · rw [div_lt_iff₀ h]
    nlinarith [mul_nonneg (show 0 ≤ d by linarith) (show 0 ≤ d-900 by linarith)]

theorem decode (d v : ℚ) (hd : d ≠ 0) :
    (d^2 * (1-(1-(15*d+1800*(1+22*v))/d^2)) - 15*d - 1800) / 39600 = v := by
  field_simp
  ring

#print axioms determinant
#print axioms inverse
#print axioms diagonal
#print axioms chart
#print axioms decode
end AggregatePairing
