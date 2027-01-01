import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrefixTuples
open Finset

/-- Apply to the tuples fixing at least x bits. Each such tuple admits
    at most B arrays, including the case with repeated entries. -/
theorem cover {T A : Type} [DecidableEq A]
    (tuples : Finset T) (compatible : T → Finset A) (B k s : ℕ)
    (count : tuples.card ≤ (2 ^ k) ^ s)
    (small : ∀ t ∈ tuples, (compatible t).card ≤ B) :
    (tuples.biUnion compatible).card ≤ 2 ^ (k*s) * B := by
  calc
    _ ≤ ∑ t ∈ tuples, (compatible t).card := card_biUnion_le
    _ ≤ ∑ _t ∈ tuples, B := sum_le_sum small
    _ = tuples.card * B := by simp
    _ ≤ _ := by rw [pow_mul]; exact Nat.mul_le_mul_right _ count

theorem block (a b l : ℝ) (lower : a ≤ l) (upper : l ≤ b) :
    a^2 + (l-a)*(a+b) - l^2 = (l-a)*(b-l) ∧
    0 ≤ a^2 + (l-a)*(a+b) - l^2 ∧
    (a^2 + (l-a)*(a+b) - l^2 = 0 ↔ l = a ∨ l = b) := by
  have e : a^2 + (l-a)*(a+b) - l^2 = (l-a)*(b-l) := by ring
  refine ⟨e, ?_, ?_⟩
  · rw [e]
    exact mul_nonneg (sub_nonneg.mpr lower) (sub_nonneg.mpr upper)
  · rw [e, mul_eq_zero, sub_eq_zero, sub_eq_zero, eq_comm (a := b)]

/-- Positions and anchors indexed from zero. An observed index l records
    the prefix of length l+1. The all-zero prefix makes no distinctions. -/
theorem lengths (p : ℕ) (seen : Finset ℕ)
    (distinguish : ∀ i, i + 1 < p →
      ∃ l ∈ seen, ¬ (i ≤ l ↔ i+1 ≤ l)) :
    p - 1 ≤ seen.card := by
  have h : range (p - 1) ⊆ seen := by
    intro i hi
    have hr := mem_range.mp hi
    obtain ⟨l, hl, ne⟩ := distinguish i (by omega)
    have eq : i = l := by omega
    rwa [eq]
  simpa using card_le_card h

end PrefixTuples

#print axioms PrefixTuples.cover
#print axioms PrefixTuples.block
#print axioms PrefixTuples.lengths
