import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PolyhedralClock

/- Crossing shores would have four nonempty regions, A only, B only,
   common and exterior. The six variables count edges between regions. -/
theorem noCross (ab ac ad bc bd cd : ℕ)
    (A : ab + ad + bc + cd = 3) (B : ab + bd + ac + cd = 3)
    (a : 3 ≤ ab + ac + ad) (b : 3 ≤ ab + bc + bd)
    (c : 3 ≤ ac + bc + cd) (d : 3 ≤ ad + bd + cd) : False := by
  omega

/- Equal small shores cannot contain one another properly or cover
   the graph. noCross then implies disjointness or equality. -/
theorem shores (a b c d : ℕ) (A : a+c = 23) (B : b+c = 23)
    (large : 46 < a+b+c+d)
    (lam : 0 < a → 0 < b → 0 < c → 0 < d → False) :
    c = 0 ∨ (a = 0 ∧ b = 0) := by
  by_cases h : c = 0
  · exact Or.inl h
  by_cases k : a = 0
  · exact Or.inr ⟨k, by omega⟩
  exact (lam (by omega) (by omega) (by omega) (by omega)).elim

/- Count pairs of consecutive positions in disjoint directed cycles.
   missed counts eligible vertices that did not actually vote. -/
theorem saturation (pairs outside missed votes n : ℕ)
    (count : n = 23 * (2*pairs) + outside)
    (cap : votes + missed = 12*pairs + 11*pairs) :
    2*votes ≤ n ∧ (2*votes = n ↔ outside = 0 ∧ missed = 0) := by
  omega

theorem price {n pairs d front back s : ℕ}
    (cover : n = 23 * (2*pairs))
    (rings : pairs = 2*d * (front + back))
    (frontSize : front = s^2) (backSize : back = s^2) :
    n = 184*d*s^2 := by
  rw [cover, rings, frontSize, backSize]
  ring

#print axioms noCross
#print axioms shores
#print axioms saturation
#print axioms price
end PolyhedralClock
