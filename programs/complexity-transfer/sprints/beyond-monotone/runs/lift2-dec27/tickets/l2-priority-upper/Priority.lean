import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Priority
open Finset

/-- If the priority index changes, the earlier winning term must
have lost a negative literal or gained a positive literal. -/
theorem pivot (u v : ℕ) (a b : ℕ → Prop)
    (ha : a u) (hb : b v) (mina : ∀ i, a i → u ≤ i)
    (minb : ∀ i, b i → v ≤ i) (diff : u ≠ v) :
    (u < v ∧ a u ∧ ¬b u) ∨ (v < u ∧ b v ∧ ¬a v) := by
  rcases lt_or_gt_of_ne diff with h | h
  · exact Or.inl ⟨h, ha, fun t => (Nat.not_le_of_gt h) (minb u t)⟩
  · exact Or.inr ⟨h, hb, fun t => (Nat.not_le_of_gt h) (mina v t)⟩

/-- A fixed output can guess its own index at most once during a run.
Charge later hits to a change of rule. -/
theorem chain (j : ℕ → ℕ) (guess : ℕ → ℕ) (L : ℕ) :
    (∑ i ∈ range (L+1), (if guess (j i) = i then 1 else 0 : ℕ)) ≤
    1 + ∑ i ∈ range L, (if j i = j (i+1) then 0 else 1 : ℕ) := by
  have aux (m : ℕ) :
      (∑ i ∈ range (m+1), (if guess (j i) = i then 1 else 0 : ℕ)) +
      (if m < guess (j m) then 1 else 0 : ℕ) ≤
      1 + ∑ i ∈ range m, (if j i = j (i+1) then 0 else 1 : ℕ) := by
    induction m with
    | zero =>
      simp only [sum_range_succ, sum_range_zero, zero_add, add_zero]
      split_ifs <;> omega
    | succ m ih =>
      rw [sum_range_succ, sum_range_succ (fun i => if j i = j (i+1) then 0 else 1)]
      by_cases eq : j m = j (m+1)
      · rw [if_pos eq, ← eq]
        split_ifs at * <;> omega
      · rw [if_neg eq]
        split_ifs at * <;> omega
  exact le_trans (Nat.le_add_right _ _) (aux L)

/-- With all queried priorities fixed, a list of answers has to
cover every remaining count. -/
theorem fixed (labels : Finset ℕ) (offset free : ℕ)
    (cover : ∀ i ≤ free, offset + i ∈ labels) :
    free+1 ≤ labels.card := by
  rw [← card_range (free+1)]
  apply card_le_card_of_injOn (fun i => offset+i)
  · exact fun i hi => cover i (Nat.le_of_lt_succ (mem_range.mp hi))
  · exact fun _ _ _ _ h => Nat.add_left_cancel h

#print axioms pivot
#print axioms chain
#print axioms fixed
end Priority
