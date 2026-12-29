import Mathlib.Tactic.IntervalCases

namespace DegreeEdge

/-- The factor 15/11 controls filler-side boundary load for any maximum
degree. X is the number of requests from the guest. M includes rank zero. -/
theorem all_orders (v X M : Nat)
    (bound : 11 * 10^9 * M ≤ 11 * (2000000 * X + v) +
      15 * (800000 * v - 1600000 * X))
    (guest : 2 * X ≤ v) :
    8192 * M ≤ 9 * v := by omega

/-- Power-of-two endpoint n, with v at or below 2443 n / 4000.
At small guest mass the degree premise makes the large-degree cut available. -/
theorem suffix (v X M8 M9 n : Nat)
    (subseq : 4000 * v ≤ 2443 * n)
    (old : 10^9 * M8 + 600000 * X ≤ 800001 * v)
    (new : 10000 * X < 9 * v →
      1000 * 10^9 * M9 ≤ 1000 * (2000000 * X + v) +
        1123 * (800000 * v - 1600000 * X)) :
    16384 * M8 ≤ 8 * n ∨ 16384 * M9 ≤ 9 * n := by
  by_cases x : 10000 * X < 9 * v
  · have := new x
    right
    omega
  · left
    omega

/-- Large split cycles. k is the number of removed chunks, u the number
of runs containing them. -/
theorem chunks (s k u : Nat) (long : 48 ≤ s) (count : 28 * k ≤ s + 36)
    (pieces : u ≤ 2) :
    11 * (k+1) ≤ s ∧ 11 * (4+2*(k+u)) ≤ 4 * s ∧
    14 * (4+2*(k+u)) ≤ s + 149 := by omega

/-- Consecutive cycles of bounded degree are batched up to 26 stubs. -/
theorem batch (d : Nat) (lo : 3 ≤ d) (hi : d ≤ 26) :
    14 ≤ (26/d)*d ∧ (26/d)*d ≤ 26 := by
  interval_cases d <;> decide

end DegreeEdge
#print axioms DegreeEdge.all_orders
#print axioms DegreeEdge.suffix
#print axioms DegreeEdge.chunks
#print axioms DegreeEdge.batch
