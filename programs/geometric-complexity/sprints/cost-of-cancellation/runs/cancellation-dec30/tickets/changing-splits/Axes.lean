import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ChangingAxes

/-- The losing target loses exactly one unit on the priced axis. -/
theorem redirect (r q L σ : ℝ) (h : r = q-σ) :
    r+σ*(L+1)-q = σ*L := by rw [h]; ring

/-- Its location identifies the axis and side from the point alone. -/
theorem identify (r q L : ℝ) (h : |r-q| < L) :
    q < r+(L+1) ∧ r-(L+1) < q := by
  rcases abs_lt.mp h with ⟨hl,hr⟩
  constructor <;> linarith

/-- The same peak can beat the cube on the two-price primary
and on the row exposing the two zero slacks. -/
theorem gap (L ε T : ℝ) (h : L*ε < 1) (k : 2*L+1 < T) :
    L*(1+ε) < L+1 ∧ L*(T+2) < (L+1)*T := by
  constructor <;> linarith

#print axioms redirect
#print axioms identify
#print axioms gap
end ChangingAxes
