import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace SelectorFaces

open Finset

/-- After a common restriction, each surviving term depends on at most b
hole labels. Choose a single h-set missed by every such dependency set. -/
theorem common_miss {α ι : Type*} [DecidableEq α] (labels : Finset α)
    (terms : Finset ι) (deps : ι → Finset α) (b h : ℕ)
    (width : ∀ i ∈ terms, (deps i).card ≤ b)
    (few : terms.card * b.choose h < labels.card.choose h) :
    ∃ H ⊆ labels, H.card = h ∧ ∀ i ∈ terms, ¬ H ⊆ deps i := by
  classical
  let covers := terms.biUnion fun i => (deps i).powersetCard h
  have small : covers.card < (labels.powersetCard h).card := by
    rw [card_powersetCard]
    calc
      _ ≤ ∑ i ∈ terms, ((deps i).powersetCard h).card := card_biUnion_le
      _ ≤ ∑ _i ∈ terms, b.choose h := by
        refine sum_le_sum fun i hi => ?_
        rw [card_powersetCard]
        exact Nat.choose_le_choose h (width i hi)
      _ = terms.card * b.choose h := by simp
      _ < _ := few
  have nsub : ¬ labels.powersetCard h ⊆ covers :=
    fun sub => (not_le_of_gt small) (card_le_card sub)
  obtain ⟨H, good, absent⟩ := not_subset.mp nsub
  obtain ⟨sub, size⟩ := mem_powersetCard.mp good
  exact ⟨H, sub, size, fun i hi inc =>
    absent (mem_biUnion.mpr ⟨i, hi, mem_powersetCard.mpr ⟨inc, size⟩⟩)⟩

/-- Cancellation for an arbitrary test oblivious to one selected hole label.
Index the two signed terms by J and J union {missing}. Their signs differ.
The full proper marginal that omits the missing label is left over. -/
theorem erase_missing {α : Type*} [DecidableEq α] (H : Finset α) (x : α)
    (g : Finset α → ℝ)
    (cancel : ∀ J ∈ (H.erase x).powerset, J ≠ H.erase x → g (insert x J) = -g J)
    (full : g H = 0) (mem : x ∈ H) :
    ∑ J ∈ H.powerset, g J = g (H.erase x) := by
  classical
  let S := H.erase x
  have notin : x ∉ S := by simp [S]
  have recover : insert x S = H := insert_erase mem
  suffices ∑ J ∈ (insert x S).powerset, g J = g S by
    rwa [recover] at this
  rw [sum_powerset_insert notin, ← sum_add_distrib]
  rw [sum_eq_single_of_mem S (mem_powerset.mpr (Subset.refl S))]
  · simp [recover, full]
  · intro J hJ ne
    rw [cancel J hJ ne, add_neg_cancel]

/-- A surviving auxiliary condition can be any Boolean predicate on the
raw bits. Bound its signed pairing by the number of full raw cells. -/
theorem expand_test {α : Type*} (cells : Finset α) (f : α → ℝ)
    (d : ℝ) (bound : ∀ a ∈ cells, |f a| ≤ d) :
    |∑ a ∈ cells, f a| ≤ (cells.card : ℝ) * d := by
  apply (abs_sum_le_sum_abs _ cells).trans
  simpa using (sum_le_sum bound)

#print axioms common_miss
#print axioms erase_missing
#print axioms expand_test

end SelectorFaces
