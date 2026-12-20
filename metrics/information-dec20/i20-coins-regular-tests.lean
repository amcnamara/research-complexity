import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GroupedTests

/-- The scaled charge, with the target entropy discrepancy as input. -/
theorem cross {b s msg info src marg ref joint site leakage err : ℝ}
    (budget : msg + src - joint ≤ b + s)
    (base : info ≤ msg)
    (close : marg ≤ src + err)
    (cond : joint ≤ site)
    (pay : site ≤ ref + leakage) :
    info + marg - ref ≤ b + s + leakage + err := by linarith

/-- Conditional total correlation of a paid race once its recovered
empirical law and transmitted label entropy have been bounded. -/
theorem race {before loss label upper prior post err : ℝ}
    (type : prior - err ≤ before)
    (charge : loss ≤ label + err)
    (size : label ≤ prior - post + err)
    (decode : upper ≤ post + err) :
    upper - (before - loss) ≤ 4*err := by linarith

theorem pair {l d : ℝ} (one : 0.02806812 < l) (cost : l ≤ 0.025 + d) :
    0.00306812 < d := by linarith

#print axioms cross
#print axioms race
#print axioms pair
end GroupedTests
