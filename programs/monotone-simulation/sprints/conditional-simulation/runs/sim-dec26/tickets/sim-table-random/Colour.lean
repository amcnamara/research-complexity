import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RandomMask
open Finset

/-- Move one label from a class of size a+1 to a class of size b.
    This is the contribution with exactly g-1 outside colours. -/
theorem balance (a b j : ℕ) (larger : b ≤ a) :
    a.choose (j+1) + (b+1).choose (j+1) ≤
      (a+1).choose (j+1) + b.choose (j+1) := by
  rw [Nat.choose_succ_succ', Nat.choose_succ_succ']
  have := Nat.choose_le_choose j larger
  omega

/-- Each completion event after a challenge has its own fresh labels. -/
theorem completion {α : Type} [DecidableEq α] (D I : Finset α) (h : ℕ)
    (full : D.card = h) (short : I.card < h) :
    (D \ I).Nonempty ∧ (D \ I).card = h - (D ∩ I).card := by
  have room : I.card < D.card := short.trans_eq full.symm
  obtain ⟨i, hi, outside⟩ := exists_mem_not_mem_of_card_lt_card room
  refine ⟨⟨i, mem_sdiff.mpr ⟨hi,outside⟩⟩, ?_⟩
  have := card_sdiff_add_card_inter D I
  omega

/-- Conditional hit chance in one product erasure. No independence
    between the hit events on different edges is needed. -/
theorem hitBound {A J : Type} [DecidableEq A]
    (edges : Finset J) (hits : J → Finset A) (weight : A → ℝ)
    (pos : ∀ a, 0 ≤ weight a) (loss : J → ℝ)
    (bound : ∀ j ∈ edges, ∑ a ∈ hits j, weight a ≤ loss j) :
    ∑ a ∈ edges.biUnion hits, weight a ≤ ∑ j ∈ edges, loss j := by
  apply le_trans _ (sum_le_sum bound)
  classical
  clear bound
  induction edges using Finset.induction_on with
  | empty => simp
  | @insert j js fresh ih =>
    rw [biUnion_insert, sum_insert fresh]
    have u : (∑ a ∈ hits j ∪ js.biUnion hits, weight a) +
        (∑ a ∈ hits j ∩ js.biUnion hits, weight a) =
        (∑ a ∈ hits j, weight a) + ∑ a ∈ js.biUnion hits, weight a := sum_union_inter
    have nn : 0 ≤ ∑ a ∈ hits j ∩ js.biUnion hits, weight a :=
      sum_nonneg fun a _ => pos a
    linarith

#print axioms balance
#print axioms completion
#print axioms hitBound
end RandomMask
