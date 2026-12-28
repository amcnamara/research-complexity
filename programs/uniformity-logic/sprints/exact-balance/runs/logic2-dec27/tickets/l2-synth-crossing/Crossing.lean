import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UpperCrossing
open Finset
variable {I : Type*} [Fintype I]

/- On every input length, successful positions outside the comparison
   must be paid for with one of the allowed error events. -/
omit [Fintype I] in
theorem cross [DecidableEq I] (actual ideal err : Finset I)
    (cover : actual ⊆ ideal ∪ err) (k s : ℕ) (passes : k ≤ actual.card)
    (small : ideal.card + s ≤ k) : s ≤ err.card := by
  have a := (card_le_card cover).trans (card_union_le _ _)
  omega

theorem eventSum (hit error : I → ℝ) (c z : ℝ)
    (bound : ∀ i, hit i ≤ c * error i + z) :
    ∑ i, hit i ≤ c * ∑ i, error i + (Fintype.card I : ℝ) * z := by
  have b := sum_le_sum (s := univ) (fun i _ => bound i)
  rw [sum_add_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at b
  exact b

/- For labeled samples, each column can add at most one position.
   For every zero of the base vector some column changes exactly that
   position. At saturation there is an unchanged column. -/
theorem maximum [DecidableEq I] {R : Type*} (base : Finset I) (A : R → Finset I)
    (one : ∀ r, (A r \ base).card ≤ 1)
    (full : base = univ → ∃ r, A r = base)
    (add : ∀ i, i ∉ base → ∃ r, A r = insert i base) :
    (∀ r, (A r).card ≤ min (Fintype.card I) (base.card+1)) ∧
    (∃ r, (A r).card = min (Fintype.card I) (base.card+1)) := by
  constructor
  · intro r
    refine le_min (card_le_univ _) ?_
    have cover : A r ⊆ base ∪ (A r \ base) := by
      intro i hi
      by_cases b : i ∈ base
      · exact mem_union_left _ b
      · exact mem_union_right _ (mem_sdiff.mpr ⟨hi,b⟩)
    have a := (card_le_card cover).trans (card_union_le _ _)
    have b := one r
    omega
  · by_cases all : base = univ
    · obtain ⟨r, hr⟩ := full all
      exact ⟨r, by simp [hr, all]⟩
    · obtain ⟨i, hi⟩ : ∃ i, i ∉ base := by
        by_contra! h
        apply all
        ext i
        simp [h]
      obtain ⟨r, hr⟩ := add i hi
      have cap := card_le_univ (A r)
      rw [hr, card_insert_of_not_mem hi] at cap
      exact ⟨r, by rw [hr, card_insert_of_not_mem hi, min_eq_right cap]⟩

#print axioms cross
#print axioms eventSum
#print axioms maximum
end UpperCrossing
