import Mathlib.Tactic

namespace LiftThree.SupportedBand

/-- Two components containing strictly more than half the vertices meet.
    If each later component meeting the old one stays inside, the defect can
    move to the new one before the new edges are exposed. -/
theorem nested {V : Type} [Fintype V] (old next : Finset V)
    (h₁ : Fintype.card V < 2 * old.card) (h₂ : Fintype.card V < 2 * next.card)
    (component : ∀ u ∈ old, u ∈ next → next ⊆ old) : next ⊆ old := by
  classical
  have hu := Finset.card_le_univ (old ∪ next)
  have hc := Finset.card_union_add_card_inter old next
  have hi : 0 < (old ∩ next).card := by omega
  obtain ⟨v,hv⟩ := Finset.card_pos.mp hi
  exact component v (Finset.mem_inter.mp hv).1 (Finset.mem_inter.mp hv).2

/-- Budget for all constants and repeated wires at once, and the actual
    physical weight delivered with the complemented selection digits. -/
theorem pad (a b v n w r k d : ℕ)
    (low : b + v + w * (k - 1) ≤ a) (high : a ≤ b + v + d)
    (rank : r < k) (lo : v + w * r ≤ n) (hi : n < v + w * (r + 1)) :
    let ones := a - (b + v + w * (k - 1))
    let extra := ones + w * (k - 1 - r)
    ones + w * (k - 1) ≤ d ∧ extra ≤ d ∧
      a ≤ b + n + extra ∧ b + n + extra < a + w := by
  have h : w * (k - 1 - r) + w * r = w * (k - 1) := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (by omega : r ≤ k - 1)]
  rw [Nat.mul_add, Nat.mul_one] at hi
  dsimp
  omega

/-- The switch's odd mode is sufficient with one extra tuple. -/
theorem switch (enabled y : Bool) :
    (∃ u v : Bool, (u = v ∨ (enabled = true ∧ u = false ∧ v = true)) ∧
      xor u v = y) ↔ (y = false ∨ enabled = true) := by
  cases enabled <;> cases y <;> decide

end LiftThree.SupportedBand
