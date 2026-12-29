import Mathlib.Algebra.BigOperators.Ring.Finset

import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

namespace StableVotes

/-- Bound the positions with more than half of the repair labels unstable.
    Apply 'perRepair' to the chain of each repair for the premise. -/
theorem tooMany {L K : ℕ} (pos : 0 < L) (cost : ℕ → Fin L → ℕ)
    (S : Finset ℕ)
    (budget : ∀ j, ∑ i ∈ S, cost i j ≤ K-1)
    (bad : ∀ i ∈ S, L ≤ 2 * ∑ j, cost i j) :
    S.card ≤ 2 * (K-1) := by
  have h : ∑ i ∈ S, ∑ j, cost i j ≤ L * (K-1) := by
    rw [Finset.sum_comm]
    calc
      _ ≤ ∑ _j : Fin L, (K-1) := Finset.sum_le_sum (fun j _ => budget j)
      _ = L * (K-1) := by simp
  apply Nat.le_of_mul_le_mul_right _ pos
  calc
    S.card * L = ∑ _i ∈ S, L := by simp
    _ ≤ ∑ i ∈ S, 2 * ∑ j, cost i j := Finset.sum_le_sum bad
    _ = 2 * ∑ i ∈ S, ∑ j, cost i j := by rw [Finset.mul_sum]
    _ ≤ 2 * (L * (K-1)) := Nat.mul_le_mul_left _ h
    _ = 2 * (K-1) * L := by rw [Nat.mul_comm L, Nat.mul_assoc]

/-- At the common threshold, no choices of off-promise votes can interfere. -/
theorem threshold {a K yes no : ℕ} (many : 4*(K-1) < a)
    (positive : a ≤ yes + (K-1))
    (negative : no ≤ (K-1) + 2*(K-1)) :
    no < a-(K-1) ∧ a-(K-1) ≤ yes := by omega

/-- An endpoint tie fixes every intermediate word in the order interval. -/
theorem between {α : Type} [Preorder α] {p : α → ℕ} (hp : Monotone p)
    {x y z : α} (hx : x ≤ z) (hy : z ≤ y) (eq : p x = p y) :
    p z = p x := by
  have := hp hx
  have := hp hy
  omega

#print axioms tooMany
#print axioms threshold
#print axioms between
end StableVotes
