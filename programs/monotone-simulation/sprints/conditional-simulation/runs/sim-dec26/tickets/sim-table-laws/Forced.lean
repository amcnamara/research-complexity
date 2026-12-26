import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace TableLaws
open Finset

variable {α : Type} [DecidableEq α]

noncomputable def mean (u : ℝ) (U : Finset α) (F : Finset α → ℝ) :=
  ∑ T ∈ U.powerset, u^T.card * (1-u)^(U.card - T.card) * F T

theorem expose (u : ℝ) (U : Finset α) (a : α) (ha : a ∉ U)
    (F : Finset α → ℝ) :
    mean u (insert a U) F =
      (1-u) * mean u U F + u * mean u U (fun T => F (insert a T)) := by
  unfold mean
  rw [sum_powerset_insert ha, mul_sum, mul_sum]
  congr 1
  · apply sum_congr rfl
    intro T ht
    have le := card_le_card (mem_powerset.mp ht)
    have card : (insert a U).card = U.card + 1 := by simp [ha]
    rw [card, show U.card + 1 - T.card = U.card - T.card + 1 by omega, pow_succ]
    ring
  · apply sum_congr rfl
    intro T ht
    have at' : a ∉ T := fun h => ha (mem_powerset.mp ht h)
    simp [ha, at', pow_succ]
    ring

/-- Forcing an arbitrary set into a fresh mask is the conditional
    distribution given its inclusion. This is (13) for one residual,
    with the normalizing probability multiplied through. -/
theorem force (u : ℝ) (U R : Finset α) (h : R ⊆ U) (F : Finset α → ℝ) :
    u ^ R.card * mean u U (fun T => F (R ∪ T)) =
      mean u U (fun T => if R ⊆ T then F T else 0) := by
  induction R using Finset.induction_on generalizing U F with
  | empty => simp
  | @insert a R hR ih =>
    obtain ⟨hu, sub⟩ := insert_subset_iff.mp h
    let V := U.erase a
    have hv : a ∉ V := by simp [V]
    have hr : R ⊆ V := subset_erase.mpr ⟨sub, hR⟩
    have same : insert a V = U := insert_erase hu
    have zero : mean u V (fun T => if insert a R ⊆ T then F T else 0) = 0 := by
      apply sum_eq_zero
      intro T ht
      have hat : a ∉ T := fun t => hv (mem_powerset.mp ht t)
      simp [insert_subset_iff, hat]
    have small : ∀ T : Finset α, insert a R ⊆ insert a T ↔ R ⊆ T := by
      intro T
      rw [insert_subset_iff]
      refine ⟨fun h' i hi => ?_, fun h' => ⟨mem_insert_self _ _, ?_⟩⟩
      · rcases mem_insert.mp (h'.2 hi) with rfl | hmem
        · contradiction
        · exact hmem
      · exact h'.trans (subset_insert _ _)
    rw [← same, expose u V a hv, expose u V a hv, zero]
    have step := ih V hr (fun T => F (insert a T))
    simp only [insert_union, union_insert, insert_idem, small]
    rw [show (insert a R).card = R.card + 1 by simp [hR], pow_succ, ← step]
    ring

/-- Density identity for an arbitrary finite mixture of forced residuals,
    before choosing a payoff. -/
theorem mixture (u : ℝ) (hu : 0 < u) (U : Finset α) (law : Finset (Finset α))
    (p : Finset α → ℝ) (sub : ∀ R ∈ law, R ⊆ U) (F : Finset α → ℝ) :
    (∑ R ∈ law, p R * mean u U (fun T => F (R ∪ T))) =
      mean u U (fun T => (∑ R ∈ law, if R ⊆ T then p R / u^R.card else 0) * F T) := by
  calc
    _ = ∑ R ∈ law, p R / u^R.card *
        mean u U (fun T => if R ⊆ T then F T else 0) := by
      apply sum_congr rfl
      intro R hr
      rw [← force u U R (sub R hr), ← mul_assoc, div_mul_cancel₀ _ (pow_ne_zero _ hu.ne')]
    _ = _ := by
      unfold mean
      simp only [sum_mul, mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro T _
      apply sum_congr rfl
      intro R _
      split <;> ring

#print axioms expose
#print axioms force
#print axioms mixture
end TableLaws
