import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union

namespace ReaderCells
open Finset

/-- A Gram correction on the sampled support gives the prescribed moments.
    The real function p represents the original point masses. -/
theorem corrected {X A : Type*} [Fintype X] [Fintype A]
    (v : X → A → ℝ) (p : X → ℝ) (c target : A → ℝ)
    (system : ∀ i, (∑ j, (∑ x, p x * v x i * v x j) * c j) = target i)
    (i : A) :
    (∑ x, p x * (∑ j, v x j * c j) * v x i) = target i := by
  calc
    _ = ∑ x, ∑ j, (p x * v x i * v x j) * c j := by
      apply sum_congr rfl
      intro x _
      rw [mul_right_comm, mul_sum]
      apply sum_congr rfl
      intro j _
      simp only [mul_assoc]
    _ = _ := by
      rw [sum_comm, ← system i]
      simp only [sum_mul]

/-- Alternative realizations may be chosen separately for each operation.
    A simultaneous lower bound on their union forces many operations to
    meet any specified subset, regardless of the realization. -/
theorem forced {I X : Type*} [Fintype I] [Fintype X]
    [DecidableEq I] [DecidableEq X] (b d : ℕ) (A : I → Finset X → Prop)
    (possible : ∀ i, ∃ s, A i s) (budget : ∀ i s, A i s → s.card ≤ b)
    (cover : ∀ f : I → Finset X, (∀ i, A i (f i)) →
      (univ \ univ.biUnion f).card ≤ d)
    (J : Finset X) (H : Finset I)
    (avoid : ∀ i, i ∉ H → ∃ s, A i s ∧ Disjoint s J) :
    J.card ≤ d + H.card * b := by
  have existence (i : I) : ∃ s, A i s ∧ (i ∉ H → Disjoint s J) := by
    by_cases hi : i ∈ H
    · obtain ⟨s, hs⟩ := possible i
      exact ⟨s, hs, fun h => False.elim (h hi)⟩
    · obtain ⟨s, hs, hj⟩ := avoid i hi
      exact ⟨s, hs, fun _ => hj⟩
  let f : I → Finset X := fun i => (existence i).choose
  have valid (i : I) : A i (f i) := (existence i).choose_spec.1
  have subset : J ⊆ (univ \ univ.biUnion f) ∪ H.biUnion f := by
    intro x hx
    by_cases hm : x ∈ univ.biUnion f
    · obtain ⟨i, _, hi⟩ := mem_biUnion.mp hm
      have h : i ∈ H := by
        by_contra hn
        have hd : Disjoint (f i) J := (existence i).choose_spec.2 hn
        exact disjoint_left.mp hd hi hx
      exact mem_union_right _ (mem_biUnion.mpr ⟨i, h, hi⟩)
    · exact mem_union_left _ (mem_sdiff.mpr ⟨mem_univ x, hm⟩)
  have small : (H.biUnion f).card ≤ H.card * b := by
    calc
      _ ≤ ∑ i ∈ H, (f i).card := card_biUnion_le
      _ ≤ ∑ _i ∈ H, b := sum_le_sum fun i _ => budget i _ (valid i)
      _ = _ := by simp
  exact (card_le_card subset).trans
    ((card_union_le _ _).trans (Nat.add_le_add (cover f valid) small))

#print axioms corrected
#print axioms forced
end ReaderCells
