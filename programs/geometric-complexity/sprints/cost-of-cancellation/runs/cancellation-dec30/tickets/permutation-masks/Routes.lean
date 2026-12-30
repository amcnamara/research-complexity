import Mathlib.Tactic.Abel
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic

namespace PermutationMasks

open Finset

/-- Each pair of route residuals has the same arc charge. The state
    is the difference of the two forward values on the visited wire. -/
theorem paired_sum (n : ℕ) (plus blank toll : ℕ → ℝ) :
    ∑ i ∈ range n, ((plus (i+1) - (plus i + toll i)) -
                      (blank (i+1) - (blank i + toll i))) =
      (plus n - blank n) - (plus 0 - blank 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    abel

/-- The wire visited next can depend on the entire error history.
    Keep already decoded endpoints in the state when starting a new path. -/
theorem decode_count {α β : Type} (A : Finset α) (n k : ℕ)
    (state : α → ℕ → β) (bit : α → ℕ → Bool)
    (guess : ℕ → β → Bool) (step : ℕ → β → Bool → β)
    (start : ∀ a ∈ A, ∀ b ∈ A, state a 0 = state b 0)
    (law : ∀ a ∈ A, ∀ i < n, state a (i+1) = step i (state a i) (bit a i))
    (distinct : ∀ a ∈ A, ∀ b ∈ A, state a n = state b n → a = b)
    (limit : ∀ a ∈ A, ((range n).filter
        fun i => bit a i ≠ guess i (state a i)).card ≤ k) :
    A.card ≤ ∑ j ∈ range (k+1), n.choose j := by
  classical
  let err (a : α) := (range n).filter fun i => bit a i ≠ guess i (state a i)
  have hinj : Set.InjOn err (↑A : Set α) := by
    intro a ha b hb eq
    apply distinct a ha b hb
    suffices ∀ i, i ≤ n → state a i = state b i from this n le_rfl
    intro i hi
    induction i with
    | zero => exact start a ha b hb
    | succ i ih =>
      have lt : i < n := hi
      have same := ih (Nat.le_of_lt lt)
      have test : i ∈ err a ↔ i ∈ err b := by rw [eq]
      simp only [err, mem_filter, mem_range, lt, true_and, same] at test
      have val : bit a i = bit b i := by
        cases h₁ : bit a i <;> cases h₂ : bit b i <;>
          cases h₃ : guess i (state b i) <;> simp_all
      rw [law a ha i lt, law b hb i lt, same, val]
  let layer (j : ℕ) := (range n).powersetCard j
  have cover : A.image err ⊆ (range (k+1)).biUnion layer := by
    intro E hE
    obtain ⟨a, ha, rfl⟩ := mem_image.mp hE
    exact mem_biUnion.mpr ⟨_, mem_range.mpr (Nat.lt_succ_of_le (limit a ha)),
      mem_powersetCard.mpr ⟨filter_subset _ _, rfl⟩⟩
  rw [← card_image_of_injOn hinj]
  apply (card_le_card cover).trans
  apply card_biUnion_le.trans
  simp [layer, card_powersetCard]

#print axioms paired_sum
#print axioms decode_count

end PermutationMasks
