import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/-!
The event tree for one supplied message. Atoms can include the two
bit indices for a slot. Each actual sample has at most one atom per slot.
-/
namespace Redesign
open Finset
open scoped Classical

variable {I : Type} [DecidableEq I] (danger : Finset I → Finset I)

noncomputable def ends : ℕ → Finset I → Finset (Finset I)
  | 0, T => {T}
  | n+1, T => (danger T \ T).biUnion (fun i => ends n (insert i T))

theorem end_size (n : ℕ) (T U : Finset I) (h : U ∈ ends danger n T) :
    U.card = T.card + n := by
  induction n generalizing T with
  | zero =>
    simp only [ends, mem_singleton] at h
    rw [h, Nat.add_zero]
  | succ n ih =>
    rw [ends] at h
    obtain ⟨i, hi, h⟩ := mem_biUnion.mp h
    have eq := ih (insert i T) h
    rw [card_insert_of_not_mem (mem_sdiff.mp hi).2] at eq
    omega

theorem end_count (B : ℕ) (degree : ∀ T, (danger T).card ≤ B)
    (n : ℕ) (T : Finset I) : (ends danger n T).card ≤ B ^ n := by
  induction n generalizing T with
  | zero => simp [ends]
  | succ n ih =>
    rw [ends]
    apply card_biUnion_le.trans
    apply le_trans (sum_le_sum (fun i _ => ih (insert i T)))
    have bound : (danger T \ T).card ≤ B := (card_le_card sdiff_subset).trans (degree T)
    simpa [sum_const, pow_succ, Nat.mul_comm] using Nat.mul_le_mul_right (B^n) bound

/- If a successful sample has no early replay with at most n changes,
it contains all the atoms of at least one length-n path. -/
theorem dichotomy (S : Finset I) (back : Finset I → Prop)
    (replay : ∀ T, T ⊆ S → Disjoint (danger T) (S \ T) → back T)
    (n : ℕ) (T : Finset I) (sub : T ⊆ S) :
    (∃ U ∈ ends danger n T, U ⊆ S) ∨
      (∃ U, U ⊆ S ∧ U.card ≤ T.card + n ∧ back U) := by
  induction n generalizing T with
  | zero =>
    exact .inl ⟨T, by simp [ends], sub⟩
  | succ n ih =>
    by_cases h : Disjoint (danger T) (S \ T)
    · exact .inr ⟨T, sub, Nat.le_add_right _ _, replay T sub h⟩
    obtain ⟨i, hi, rest⟩ := not_disjoint_iff.mp h
    obtain ⟨mem, fresh⟩ := mem_sdiff.mp rest
    rcases ih (insert i T) (insert_subset mem sub) with ⟨U, hU, le⟩ | ⟨U, le, card, hb⟩
    · left
      refine ⟨U, ?_, le⟩
      rw [ends]
      exact mem_biUnion.mpr ⟨i, mem_sdiff.mpr ⟨hi, fresh⟩, hU⟩
    · rw [card_insert_of_not_mem fresh] at card
      exact .inr ⟨U, le, by omega, hb⟩

#print axioms end_size
#print axioms end_count
#print axioms dichotomy
end Redesign
