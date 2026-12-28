import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TraceGate

def gate (p : ℝ) := 4*p*(1-p)

theorem range (p : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) :
    0 ≤ gate p ∧ gate p ≤ 1 := by
  unfold gate
  constructor
  · exact mul_nonneg (mul_nonneg (by linarith) lo) (sub_nonneg.mpr hi)
  · linarith [sq_nonneg (1-2*p)]

/- Probabilities for one specified triple. Complements and permutations
   exhaust the other six patterns. -/
theorem constant (p : ℝ) :
    ((1-p)^3 + p^3)/2 = (1 - gate p)/2 + gate p/8 := by unfold gate; ring

theorem mixed (p : ℝ) :
    (p*(1-p)^2 + (1-p)*p^2)/2 = gate p/8 := by unfold gate; ring

theorem fourth (p : ℝ) (pos : 0 < p) (small : p < 1/2) :
    (1-2*p)^4 < 1 - gate p := by
  have a : 0 < (1-2*p)^2 := sq_pos_of_pos (by linarith)
  have b : 0 < gate p := mul_pos (by linarith) (by linarith)
  have c := mul_pos a b
  unfold gate at c ⊢
  linarith

#print axioms range
#print axioms constant
#print axioms mixed
#print axioms fourth
end TraceGate
