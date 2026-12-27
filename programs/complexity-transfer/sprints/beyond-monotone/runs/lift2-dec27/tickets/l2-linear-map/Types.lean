import Mathlib.Tactic.Ring
import Mathlib.Tactic.IntervalCases

namespace GateTypes

/-- The profile inequalities for low rank are hypotheses. The last two
    comparisons bound the deficit and the unconditional producer capacity. -/
theorem low (r K : ℕ) (small : r ≤ 7)
    (basic : K < 2^r)
    (four : r = 4 → K ≤ 10) (five : r = 5 → K ≤ 14)
    (six : r = 6 → K ≤ 22) (seven : r = 7 → K ≤ 33) :
    808*K ≤ 11*(528+17*2^r) ∧ 8*K ≤ 7*2^r := by
  interval_cases r <;> norm_num at * <;> omega

theorem linearBelowPower (r : ℕ) (large : 8 ≤ r) : 32*r ≤ 2^r := by
  induction r, large using Nat.le_induction with
  | base => decide
  | succ n hn ih => rw [pow_succ]; omega

theorem high (r K : ℕ) (large : 8 ≤ r) (bound : 2*K ≤ 11*r) :
    808*K ≤ 11*(528+17*2^r) ∧ 8*K ≤ 7*2^r := by
  have := linearBelowPower r large
  omega

/-- Inputs to the exceptional gates are counted at most twice per gate.
    C = 3 or 7 is the directional triangle factor. -/
theorem gates (C h gap k n X Q : ℕ) (pos : 0 < Q)
    (triangle : gap ≤ C*h)
    (rows : h*Q ≤ 1616*X)
    (cut : n*X ≤ 2*k*7*Q) :
    n*gap ≤ C*1616*14*k := by
  apply le_of_mul_le_mul_right _ pos
  calc
    n * gap * Q ≤ n * (C*h) * Q := by gcongr
    _ = n*C*(h*Q) := by ring
    _ ≤ n*C*(1616*X) := by gcongr
    _ = C*1616*(n*X) := by ring
    _ ≤ C*1616*(2*k*7*Q) := by gcongr
    _ = C*1616*14*k*Q := by ring

#print axioms low
#print axioms linearBelowPower
#print axioms high
#print axioms gates
end GateTypes
