import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Int.Cast.Lemmas
import Mathlib.Tactic.Linarith

namespace TruthCharacters
open Finset

variable {I C X Y : Type} [Fintype I] [Fintype C] [Fintype X] [Fintype Y]

lemma cancel (f : I → ℤ) (flip : I ≃ I) (neg : ∀ i, f (flip i) = -f i) :
    ∑ i, f i = 0 := by
  have eq := Equiv.sum_comp flip f
  simp_rw [neg, sum_neg_distrib] at eq
  omega

/-- For a nonempty parity, all nonroot field elements have cancelling fibres. -/
theorem column [DecidableEq X] (w : X → Y → ℤ) (roots : Finset X)
    (d : ℕ) (small : roots.card ≤ d) (bound : ∀ x y, w x y ≤ 1)
    (flip : ∀ x, x ∉ roots → ∃ e : Y ≃ Y, ∀ y, w x (e y) = -w x y) :
    ∑ x, ∑ y, w x y ≤ (d : ℤ) * Fintype.card Y := by
  calc
    _ ≤ ∑ x, if x ∈ roots then (Fintype.card Y : ℤ) else 0 := by
        apply sum_le_sum
        intro x _
        by_cases h : x ∈ roots
        · rw [if_pos h]
          simpa using sum_le_sum (s := (univ : Finset Y))
            (fun y _ => bound x y)
        · obtain ⟨e, he⟩ := flip x h
          rw [if_neg h, cancel _ e he]
    _ = (roots.card : ℤ) * Fintype.card Y := by
        rw [← sum_filter]
        simp
    _ ≤ _ := mul_le_mul_of_nonneg_right (by exact_mod_cast small) (by simp)

/-- C indexes combinations of independent equations. At a failed point,
    toggling one violated equation negates every character. -/
theorem flat [DecidableEq C] (hit : I → Prop) [DecidablePred hit]
    (w : I → C → ℤ) (zero : C) (R : ℤ)
    (yes : ∀ i, hit i → ∀ c, w i c = 1)
    (no : ∀ i, ¬hit i → ∃ e : C ≃ C, ∀ c, w i (e c) = -w i c)
    (constant : ∀ i, w i zero = 1)
    (other : ∀ c, c ≠ zero → ∑ i, w i c ≤ R) (hn : 0 ≤ R) :
    ((univ.filter hit).card : ℤ) * Fintype.card C ≤
      (Fintype.card I : ℤ) + Fintype.card C * R := by
  have row (i : I) : ∑ c, w i c = if hit i then (Fintype.card C : ℤ) else 0 := by
    by_cases h : hit i
    · simp [yes i h, h]
    · obtain ⟨e, he⟩ := no i h
      rw [if_neg h, cancel _ e he]
  calc
    _ = ∑ i, ∑ c, w i c := by simp_rw [row]; rw [← sum_filter]; simp
    _ = ∑ c, ∑ i, w i c := sum_comm
    _ ≤ ∑ c : C, ((if c = zero then (Fintype.card I : ℤ) else 0) + R) := by
        refine sum_le_sum fun c _ => ?_
        by_cases h : c = zero
        · subst c; simp [constant, hn]
        · simpa [h] using other c h
    _ = _ := by simp [sum_add_distrib]

theorem fraction {hits n k m r : ℤ} (hm : 0 ≤ m) (hn : 0 ≤ n)
    (hk : 0 < k) (many : 8*m ≤ k) (small : 8*m*r ≤ n)
    (flatBound : hits*k ≤ n+k*r) : 4*m*hits ≤ n := by
  apply le_of_mul_le_mul_right _ hk
  linarith only [mul_le_mul_of_nonneg_right many hn,
    mul_le_mul_of_nonneg_right small hk.le, mul_le_mul_of_nonneg_left flatBound hm]

end TruthCharacters
#print axioms TruthCharacters.column
#print axioms TruthCharacters.flat
#print axioms TruthCharacters.fraction
