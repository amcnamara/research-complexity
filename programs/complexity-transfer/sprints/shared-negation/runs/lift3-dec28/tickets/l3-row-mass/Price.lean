import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Data.Real.Basic

namespace ProgramRows
open Finset
open scoped Classical

/-- Allocate distinct indices to the old cylinders in (12), or to
the children in (14). Eligibility can vary with the recipient. -/
theorem allocate {α ι : Type} (I : Finset ι) (domain : ι → Finset α) (h : ℕ)
    (room : ∀ i ∈ I, I.card * h ≤ (domain i).card) :
    ∃ f : ι → Finset α, (∀ i ∈ I, f i ⊆ domain i ∧ (f i).card = h) ∧
    ∀ i ∈ I, ∀ j ∈ I, i ≠ j → Disjoint (f i) (f j) := by
  induction I using Finset.induction_on with
  | empty => exact ⟨fun _ => ∅, by simp⟩
  | @insert a I ha ih =>
    simp only [card_insert_of_not_mem ha, Nat.succ_mul] at room
    obtain ⟨f, ok, sep⟩ := ih (fun i hi => by
      have := room i (mem_insert_of_mem hi)
      omega)
    have small : (I.biUnion f).card ≤ I.card * h := by
      calc
        _ ≤ ∑ i ∈ I, (f i).card := card_biUnion_le
        _ = ∑ _i ∈ I, h := sum_congr rfl (fun i hi => (ok i hi).2)
        _ = _ := by simp
    have free : h ≤ (domain a \ I.biUnion f).card := by
      have := room a (mem_insert_self a I)
      exact le_trans (by omega : h ≤ (domain a).card - (I.biUnion f).card) (le_card_sdiff _ _)
    obtain ⟨u, hu, count⟩ := exists_subset_card_eq free
    have gap (i : ι) (hi : i ∈ I) : Disjoint u (f i) := by
      apply disjoint_left.mpr
      intro x hx hy
      exact (mem_sdiff.mp (hu hx)).2 (mem_biUnion.mpr ⟨i, hi, hy⟩)
    have ne (i : ι) (hi : i ∈ I) : i ≠ a := by
      intro eq
      exact ha (eq ▸ hi)
    refine ⟨fun i => if i = a then u else f i, ?_, ?_⟩
    · intro i hi
      rcases mem_insert.mp hi with rfl | hi
      · simpa using And.intro (hu.trans sdiff_subset) count
      · simpa [ne i hi] using ok i hi
    · intro i hi j hj neq
      rcases mem_insert.mp hi with rfl | subI <;> rcases mem_insert.mp hj with rfl | subJ
      · exact (neq rfl).elim
      · simpa [ne j subJ] using gap j subJ
      · simpa [ne i subI] using (gap i subI).symm
      · simpa [ne i subI, ne j subJ] using sep i subI j subJ neq

/-- Rows meeting an old cylinder must match at an assigned location if
strictly fewer than h coordinates were omitted. -/
theorem separate {α β : Type} (old fresh : α → β) (D U G : Finset α)
    (inside : G ⊆ D) (few : (G \ U).card < G.card)
    (avoids : ∀ i ∈ G, i ∈ U → fresh i ≠ old i) :
    ¬ ∃ x : α → β, (∀ i ∈ D, x i = old i) ∧ (∀ i ∈ U, x i = fresh i) := by
  rintro ⟨x, hx, hy⟩
  apply (not_le_of_gt few)
  apply card_le_card
  intro i hi
  exact mem_sdiff.mpr ⟨hi, fun hu =>
    avoids i hi hu ((hy i hu).symm.trans (hx i (inside hi)))⟩

/-- A missed affine test reduces the remaining number of rank bands. -/
theorem rankStep {j d before after : ℕ} (room : before < (j+1)*(d+1))
    (miss : after+d < before) : after < j*(d+1) := by
  rw [Nat.succ_mul] at room
  omega

/-- Inductive step for (14) with unnormalized real masses.
The leftover event is charged once even for many children. -/
theorem total {ι : Type} (I : Finset ι) (all leftover b c : ℝ)
    (node act : ι → ℝ) (left : b * leftover ≤ all)
    (sep : ∑ i ∈ I, node i ≤ all) (hc : 0 ≤ c)
    (child : ∀ i ∈ I, b * act i ≤ c * node i) :
    b * (leftover + ∑ i ∈ I, act i) ≤ (c+1)*all := by
  rw [mul_add, add_mul, one_mul, add_comm (c * all)]
  refine add_le_add left ?_
  rw [mul_sum]
  calc
    _ ≤ ∑ i ∈ I, c * node i := sum_le_sum child
    _ = c * ∑ i ∈ I, node i := (mul_sum ..).symm
    _ ≤ _ := mul_le_mul_of_nonneg_left sep hc

#print axioms allocate
#print axioms separate
#print axioms rankStep
#print axioms total

end ProgramRows
