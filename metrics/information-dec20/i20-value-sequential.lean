import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueSequential

/-- Distinct target events on input pairs 01 and 10 must both
consume error on input pair 11. -/
theorem announced (err u v : ℝ)
    (e01 : 1/3-u ≤ err) (e10 : 1/3-v ≤ err)
    (e11 : (2/3)*(u+v) ≤ err) : 4/21 ≤ err := by
  linarith

/-- Irrevocability makes the first success probability at input 01
bound the probability of both ones at observation 01. -/
theorem causal (err r a : ℝ)
    (e00 : r-4/9 ≤ err) (e01 : a-2/3 ≤ err)
    (e11 : 2/3-(4/9)*r-(2/9)*a ≤ err) : 26/135 ≤ err := by
  linarith

theorem wire (tau : ℝ)
    (gap : (26:ℝ)/135 ≤ 4/21+4*tau) : (1:ℝ)/1890^2 ≤ tau^2 := by
  have h : 1/1890 ≤ tau := by linarith
  nlinarith

#print axioms announced
#print axioms causal
#print axioms wire
end ValueSequential
