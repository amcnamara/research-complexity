import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace RadialColumns

-- The signed reading (82) after clearing the normalizing denominator.
theorem projected (f F b B : ℝ) (hb : 0 < B) :
    B*f - F*b = B*(f - b/B*F) := by
  rw [mul_sub, ← mul_assoc B, mul_div_cancel₀ _ hb.ne', mul_comm F b]

-- A retained nonzero direction cannot lose its entire mass under projection.
theorem different (first residual P C : ℝ)
    (ha : 0 < first) (hp : 1 ≤ P) (hc : 1 < C)
    (hr : C * |residual| ≤ first) : first - residual/P ≠ 0 := by
  have pos : 0 < P := by linarith
  have aux : residual < first := by
    have h : C * |residual| < C * first :=
      hr.trans_lt (by nlinarith)
    exact (le_abs_self _).trans_lt (lt_of_mul_lt_mul_left h (by linarith))
  intro he
  have h := (div_eq_iff pos.ne').mp (sub_eq_zero.mp he).symm
  nlinarith

-- Even when the original H class splits a tie in a later prefix, the top
-- positions must be high as long as every strictly low value fits below.
theorem cutoff (rare skipped selected : ℕ) (cap : rare ≤ skipped)
    (tooMany : skipped+1 ≤ selected) (low : selected ≤ rare) : False := by
  omega

theorem selected (mass total size J : ℝ)
    (hm : 0 < mass) (hj : 0 < J) (tight : 0 ≤ 2*mass-total)
    (high : size*mass ≤ J*total) : size ≤ 2*J := by
  apply le_of_mul_le_mul_right _ hm
  nlinarith [mul_nonneg hj.le tight]

theorem segment (h s p : ℝ) : ((1-s)*h+s*p)-(1-s)*h = s*p := by ring

#print axioms projected
#print axioms different
#print axioms cutoff
#print axioms selected
#print axioms segment
end RadialColumns
