import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace MatchedSlice

/-- All four rows of A vanish on every column combination. -/
theorem neutral (a b c : ℝ) :
    let d := -2*b - 2*c
    let e := 4*a + 3*b - c
    let f := -2*a - 2*b
    let g := a + b - c
    e+a+2*b+4*f+4*c+3*g = 0 ∧
    d+2*a+4*b+2*f+4*c+2*g = 0 ∧
    e+3*a+4*b+4*f+2*c+g = 0 ∧
    d+2*e+4*b+4*f+4*c = 0 := by
  dsimp
  exact ⟨by ring, by ring, by ring, by ring⟩

/-- The nonlinear choice realizes both the additive and the logarithmic trade. -/
theorem simultaneous (w q u : ℝ) (hq : 0 < q) (hu : 0 < u)
    (he : q * (u - 1) = w) :
    0 < q*u ∧ q*u-q = w ∧ Real.log (q*u) - Real.log q = Real.log u := by
  rw [Real.log_mul hq.ne' hu.ne']
  exact ⟨mul_pos hq hu, by linarith, by ring⟩

/-- The preconditioned map sends the entire infinity ball strictly inside. -/
theorem inward (r d center distance : ℝ) (hr : r = 1 / 10^8)
    (hd : d ≤ r) (hc : center ≤ (3/10) * (2/10^9))
    (hstep : distance ≤ center + d/4) : distance < r := by
  linarith

#print axioms neutral
#print axioms simultaneous
#print axioms inward
end MatchedSlice
