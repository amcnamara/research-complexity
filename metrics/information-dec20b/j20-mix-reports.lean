import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CornerReports
open Finset
variable {I V : Type*} [DecidableEq I] [AddCommMonoid V]

/-- Representatives are chosen at minimum additive cost for each vector sum. -/
theorem compare_trace (w : I → V) (c : I → ℕ) (R : Finset (Finset I))
    (minimal : ∀ u ∈ R, ∀ v : Finset I, (∑ i ∈ u, w i) = (∑ i ∈ v, w i) →
       (∑ i ∈ u, c i) ≤ ∑ i ∈ v, c i)
    (s : Finset I) (h : R.Shatters s)
    {a b : Finset I} (ha : a ⊆ s) (hb : b ⊆ s)
    (eq : (∑ i ∈ a, w i) = ∑ i ∈ b, w i) :
    (∑ i ∈ a, c i) ≤ ∑ i ∈ b, c i := by
  obtain ⟨u, hu, hsu⟩ := h ha
  have ua : (u \ s) ∪ a = u := by
    rw [← hsu, inter_comm]
    exact sdiff_union_inter _ _
  have da : Disjoint (u \ s) a := disjoint_sdiff_self_left.mono_right ha
  have db : Disjoint (u \ s) b := disjoint_sdiff_self_left.mono_right hb
  have replace : (∑ i ∈ u, w i) = ∑ i ∈ (u \ s) ∪ b, w i := by
    rw [sum_union db, ← eq, ← sum_union da, ua]
  have m := minimal u hu _ replace
  rw [sum_union db] at m
  have decomp : (∑ i ∈ u, c i) = (∑ i ∈ u \ s, c i) + ∑ i ∈ a, c i := by
    rw [← sum_union da, ua]
  rw [decomp] at m
  exact Nat.le_of_add_le_add_left m

theorem image_bound [Fintype I] (w : I → V) (c : I → ℕ)
    (unique : Function.Injective (fun u : Finset I => ∑ i ∈ u, c i))
    (R : Finset (Finset I))
    (minimal : ∀ u ∈ R, ∀ v : Finset I, (∑ i ∈ u, w i) = (∑ i ∈ v, w i) →
       (∑ i ∈ u, c i) ≤ ∑ i ∈ v, c i)
    (r : ℕ)
    (bound : ∀ s : Finset I, (∀ a ⊆ s, ∀ b ⊆ s,
      (∑ i ∈ a, w i) = (∑ i ∈ b, w i) → a = b) → s.card ≤ r) :
    R.card ≤ ∑ j ∈ Iic r, (Fintype.card I).choose j := by
  have h : R.vcDim ≤ r := by
    apply Finset.sup_le
    intro s hs
    apply bound
    intro a ha b hb e
    have hit := mem_shatterer.mp hs
    apply unique
    exact le_antisymm (compare_trace w c R minimal s hit ha hb e)
      (compare_trace w c R minimal s hit hb ha e.symm)
  exact (R.card_le_card_shatterer.trans card_shatterer_le_sum_vcDim).trans
    (sum_le_sum_of_subset_of_nonneg (Iic_subset_Iic.mpr h) (by intros; exact Nat.zero_le _))

theorem diagonal (a b c : ℝ) (hb : 0 ≤ b) (hc : c < 0) :
    b - a ≠ 0 ∨ c - a ≠ 0 := by
  by_cases h : b - a = 0
  · right
    linarith
  · exact Or.inl h

#print axioms compare_trace
#print axioms image_bound
#print axioms diagonal
end CornerReports
