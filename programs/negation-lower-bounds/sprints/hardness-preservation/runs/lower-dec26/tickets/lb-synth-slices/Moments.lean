import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic

namespace MaskOverlap
open Finset

variable {A M : Type} [DecidableEq A]

theorem traces (T R : Finset A) (s : ℕ) :
    ((T.powersetCard s).filter (fun J => J ⊆ R)) = (T ∩ R).powersetCard s := by
  ext J
  simp only [mem_filter, mem_powersetCard, subset_inter_iff]
  exact ⟨fun h => ⟨⟨h.1.1, h.2⟩, h.1.2⟩, fun h => ⟨⟨h.1.1, h.2⟩, h.1.2⟩⟩

/-- A finite weighted live-set law. Only the inclusion bounds at
order s for subsets of T are needed. -/
theorem tail (T : Finset A) (samples : Finset M) (live : M → Finset A)
    (μ : M → ℝ) (q : ℝ) (s a : ℕ) (pos : ∀ i ∈ samples, 0 ≤ μ i)
    (incl : ∀ J ∈ T.powersetCard s, (∑ i ∈ samples with J ⊆ live i, μ i) ≤ q^s) :
    (a.choose s : ℝ) * (∑ i ∈ samples with a ≤ (T ∩ live i).card, μ i)
    ≤ (T.card.choose s : ℝ) * q^s := by
  let count (i : M) := ((T ∩ live i).card.choose s : ℝ)
  have expand (i : M) :
      count i * μ i = ∑ J ∈ T.powersetCard s, if J ⊆ live i then μ i else 0 := by
    rw [← sum_filter, traces, sum_const, card_powersetCard, nsmul_eq_mul]
  have row (i : M) (hi : i ∈ samples) :
      (a.choose s : ℝ) * (if a ≤ (T ∩ live i).card then μ i else 0) ≤ count i * μ i := by
    split
    · rename_i h
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.choose_le_choose s h)) (pos i hi)
    · rw [mul_zero]
      exact mul_nonneg (Nat.cast_nonneg _) (pos i hi)
  rw [sum_filter, mul_sum]
  apply (sum_le_sum row).trans
  simp_rw [expand]
  rw [sum_comm]
  have h := sum_le_sum (s := T.powersetCard s) (f := fun J =>
      ∑ i ∈ samples with J ⊆ live i, μ i) (g := fun _ => q^s) incl
  simp only [sum_filter, sum_const, card_powersetCard, nsmul_eq_mul] at h
  exact h

#print axioms traces
#print axioms tail
end MaskOverlap
