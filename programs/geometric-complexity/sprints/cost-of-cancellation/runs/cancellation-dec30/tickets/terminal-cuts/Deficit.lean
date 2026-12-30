import Std

/- The arithmetic step for a separation of the common-terminal digraph.
   The graph-to-count inequalities and the realizations are in proof.md. -/
namespace TerminalCuts

/-- If the cut beats deleting either population, both populations are
saturated and only one of two group profiles can occur. Here a,b count
the populations, s,t the strict terminal sides, p,q their numbers of
groups, c the common groups, e their off-diagonal cells, z the cost. -/
theorem deficit {k a b s t p q c e z : Nat}
    (source : a + t ≤ k) (target : b + s ≤ k)
    (left : s + c ≤ 2 * p) (right : t + c ≤ 2 * q)
    (cp : c ≤ p) (cq : c ≤ q) (cells : e + c = p * q)
    (forced : k + e ≤ z + s + t)
    (betterA : z < a) (betterB : z < b) :
    a + t = k ∧ b + s = k ∧ z + 1 = a ∧ z + 1 = b ∧
    p = 1 ∧ q = 1 ∧
    ((c = 1 ∧ s = 1 ∧ t = 1 ∧ e = 0) ∨
     (c = 0 ∧ s = 2 ∧ t = 2 ∧ e = 1)) := by
  have smallP : p = 1 ∨ p = 2 := by
    by_cases large : 3 ≤ p
    · have := Nat.mul_le_mul_right q large
      omega
    · omega
  have smallQ : q = 1 ∨ q = 2 := by
    by_cases large : 3 ≤ q
    · have := Nat.mul_le_mul_left p large
      omega
    · omega
  rcases smallP with rfl | rfl <;> rcases smallQ with rfl | rfl <;> omega

end TerminalCuts

#print axioms TerminalCuts.deficit
