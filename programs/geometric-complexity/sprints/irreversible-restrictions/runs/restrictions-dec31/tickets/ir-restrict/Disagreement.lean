import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace RegisterRestriction
open Finset

/-- One more high-cost minority slot, after selecting an exceptional set J.
Here T is written as L * (1 + threshold) to avoid division. -/
theorem escape {I : Type*} [DecidableEq I] (D J : Finset I) (cost : I → ℝ)
    (s L threshold : ℝ) (ht : 0 ≤ threshold)
    (few : (D.card : ℝ) ≤ s) (record : s < L)
    (demand : L * (1 + threshold) < s + ∑ i ∈ D \ J, cost i) :
    ∃ i ∈ D \ J, threshold < cost i := by
  by_contra! no
  have upper : ∑ i ∈ D \ J, cost i ≤ s * threshold := by
    have le : ((D \ J).card : ℝ) ≤ s := le_trans
      (Nat.cast_le.mpr (card_le_card sdiff_subset)) few
    calc
      _ ≤ ∑ _i ∈ D \ J, threshold := sum_le_sum no
      _ = ((D \ J).card : ℝ) * threshold := by rw [sum_const, nsmul_eq_mul]
      _ ≤ _ := mul_le_mul_of_nonneg_right le ht
  linarith [mul_le_mul_of_nonneg_right record.le ht]

/-- In the quotient by the common space, a column in the span of the
exceptions costs zero. Large residual cost therefore forces independence
even when the exception set is enlarged after seeing this probe. -/
theorem manyDisagreements {I V : Type*} [DecidableEq I]
    [AddCommGroup V] [Module ℝ V] (D : Finset I) (c : I → V)
    (cost : Finset I → I → ℝ) (s L threshold : ℝ) (k : ℕ)
    (ht : 0 ≤ threshold) (few : (D.card : ℝ) ≤ s) (record : s < L)
    (mono : ∀ J i, cost J i ≤ cost ∅ i)
    (zero : ∀ (J : Finset I) i, c i ∈ Submodule.span ℝ (c '' (J : Set I)) → cost J i = 0)
    (demand : ∀ J : Finset I, J.card ≤ k →
      L * (1 + threshold) < s + ∑ i ∈ D \ J, cost J i) :
    ∃ J : Finset I, J ⊆ D ∧ J.card = k+1 ∧ LinearIndepOn ℝ c (J : Set I) ∧
      ∀ i ∈ J, threshold < cost ∅ i := by
  suffices h : ∀ n ≤ k+1, ∃ J : Finset I, J ⊆ D ∧ J.card = n ∧
      LinearIndepOn ℝ c (J : Set I) ∧ ∀ i ∈ J, threshold < cost ∅ i from h _ le_rfl
  intro n
  induction n with
  | zero =>
    intro _
    refine ⟨∅, empty_subset _, card_empty, ?_, by simp⟩
    rw [coe_empty]
    exact linearIndepOn_empty ℝ c
  | succ n ih =>
    intro hn
    obtain ⟨J, hJ, card, lin, high⟩ := ih (by omega)
    obtain ⟨i, hi, hc⟩ := escape D J (cost J) s L threshold ht few record (demand J (by omega))
    obtain ⟨hd, hj⟩ := mem_sdiff.mp hi
    refine ⟨insert i J, insert_subset hd hJ, by simp [hj, card], ?_, ?_⟩
    · rw [coe_insert, linearIndepOn_insert (show i ∉ (J : Set I) from hj)]
      exact ⟨lin, fun h => (not_lt_of_ge ht) (zero J i h ▸ hc)⟩
    · intro j hj'
      rcases mem_insert.mp hj' with rfl | h
      · exact lt_of_lt_of_le hc (mono J _)
      · exact high j h

#print axioms escape
#print axioms manyDisagreements
end RegisterRestriction
