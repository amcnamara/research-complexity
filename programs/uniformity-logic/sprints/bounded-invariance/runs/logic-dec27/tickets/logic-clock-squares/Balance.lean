import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Balance after changing the size or vote of a corner.
The graph decoder supplies the finite sets and the rule implication below. -/
namespace SquareClock
open Finset

-- The marked isolate tells whether there are exactly i isolates.
-- The nonisolated branch does not need this information.
theorem isolateCount {i j p b : ℕ} (someIso : 0 < j) (cap : 2 * b ≤ p)
    (balance : 2 * (b + if j = i then j else 0) = p + j) : j = i := by
  by_contra h
  rw [if_neg h] at balance
  omega

variable {C V : Type} [DecidableEq V]

/-- Blocks are checked cells, not just cells in an intended graph. The votes
    in this statement and the ambient set N exclude the isolates. -/
theorem uniqueCorner {s : Finset C} {block eligible : C → Finset V}
    {corner : C → ℕ} {votes N : Finset V} {i c : ℕ}
    (mode : i = 1 ∨ i = 2)
    (sep : s.toSet.PairwiseDisjoint block)
    (inside : ∀ a ∈ s, eligible a ⊆ block a)
    (covered : s.biUnion block ⊆ N)
    (whereVotes : votes ⊆ s.biUnion eligible)
    (enough : ∀ a ∈ s, 2 ≤ #(eligible a))
    (tail : ∀ a ∈ s, #(eligible a) + corner a = c)
    (cost : ∀ a ∈ s, #(block a) = 2 * #(eligible a) + i * corner a)
    (rule : s.Nonempty → (∀ a ∈ s, (eligible a ∩ votes).Nonempty) →
      0 < ∑ a ∈ s, corner a)
    (guard : 3 ≤ #N)
    (balance : 2 * (#votes + i) = #N + i) :
    (∑ a ∈ s, corner a) = 1 ∧
    s.biUnion block = N ∧ votes = s.biUnion eligible ∧
    (∀ a ∈ s, (eligible a ∩ votes).Nonempty) ∧
    #N + i + 2 = 2 * (#s * c) + 2 * i := by
  have sep' : s.toSet.PairwiseDisjoint eligible := by
    intro a ha b hb h
    exact (sep ha hb h).mono (inside a ha) (inside b hb)
  have total : #(s.biUnion block) =
      2 * #(s.biUnion eligible) + i * (∑ a ∈ s, corner a) := by
    rw [card_biUnion sep, card_biUnion sep', mul_sum, mul_sum, ← sum_add_distrib]
    exact sum_congr rfl cost
  have tails : #(s.biUnion eligible) + (∑ a ∈ s, corner a) = #s * c := by
    rw [card_biUnion sep', ← sum_add_distrib, sum_congr rfl tail, sum_const]
    rfl
  have large := card_le_card covered
  have small := card_le_card whereVotes
  have ne : s.Nonempty := by
    refine Classical.byContradiction fun h => ?_
    have z : #(s.biUnion eligible) = 0 := by simp [not_nonempty_iff_eq_empty.mp h]
    omega
  have residual := card_sdiff_add_card_eq_card whereVotes
  have hit : ∀ a ∈ s, (eligible a ∩ votes).Nonempty := by
    intro a ha
    refine Classical.byContradiction fun h => ?_
    have sub : eligible a ⊆ s.biUnion eligible \ votes := by
      intro x hx
      exact mem_sdiff.mpr ⟨mem_biUnion.mpr ⟨a, ha, hx⟩,
        fun hv => h ⟨x, mem_inter.mpr ⟨hx, hv⟩⟩⟩
    have bad := (enough a ha).trans (card_le_card sub)
    rcases mode with rfl | rfl <;> omega
  have pos := rule ne hit
  refine ⟨?_, eq_of_subset_of_card_le covered ?_,
    eq_of_subset_of_card_le whereVotes ?_, hit, ?_⟩ <;>
    rcases mode with rfl | rfl <;> omega

#print axioms isolateCount
#print axioms uniqueCorner
end SquareClock
