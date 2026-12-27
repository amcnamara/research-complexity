import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith

/-! Necessary cost after deleting full optimal blocks and length control
for the remaining columns. The polytope and the lifting argument are separate. -/
namespace ResidueBase
open Finset

/-- Omitted columns do not enter the hypotheses. P indexes assignments on
the deleted common columns. No balance of the fibres is assumed. -/
theorem strip {I P X A : Type} [Fintype I] [Fintype P]
    (common : I → P) (base : I → X → A) (E : Set (Set X)) (n : ℕ)
    (whole : ∀ p, ∀ e ∈ E, ∀ v : X → A, ∃ i, common i = p ∧ Set.EqOn (base i) v e)
    (minimum : ∀ s : Finset I,
      (∀ e ∈ E, ∀ v : X → A, ∃ i ∈ s, Set.EqOn (base i) v e) → n ≤ s.card) :
    Fintype.card P * n ≤ Fintype.card I := by
  classical
  calc
    _ = ∑ _p : P, n := by simp
    _ ≤ ∑ p : P, (univ.filter (fun i => common i = p)).card := by
      refine sum_le_sum ?_
      intro p _
      apply minimum
      intro e he v
      obtain ⟨i, hi, hv⟩ := whole p e he v
      exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩, hv⟩
    _ = _ := by
      rw [← card_eq_sum_card_fiberwise (f := common) (fun _ _ => mem_univ _), card_univ]

/-- D is an upper bound on vertex denominators. After extracting whole
blocks at optimal vertices the remainder at each such vertex is at most D.
All other vertices have cost at least 1/D² above the optimum per column. -/
theorem short {I : Type} [Fintype I] {D B : ℚ} (mass excess : I → ℚ)
    (hD : 0 < D)
    (budget : ∑ i, excess i ≤ B)
    (localBound : ∀ i, (mass i ≤ D ∧ 0 ≤ excess i) ∨ mass i ≤ D^2 * excess i) :
    ∑ i, mass i ≤ (Fintype.card I : ℚ) * D + D^2 * B := by
  calc
    _ ≤ ∑ i, (D + D^2 * excess i) := by
      refine sum_le_sum ?_
      intro i _
      rcases localBound i with a | b
      · exact a.1.trans (le_add_of_nonneg_right (mul_nonneg (sq_nonneg _) a.2))
      · exact b.trans (le_add_of_nonneg_left hD.le)
    _ = (Fintype.card I : ℚ) * D + D^2 * ∑ i, excess i := by
      rw [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul]
    _ ≤ _ := by gcongr; exact sq_nonneg _

#print axioms strip
#print axioms short
end ResidueBase
