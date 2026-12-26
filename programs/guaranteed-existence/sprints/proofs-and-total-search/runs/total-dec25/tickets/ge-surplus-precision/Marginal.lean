import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Tactic.Ring

/-! Two cancellations with the same powerset identity. The first
uses the marginal of the lifted arrays at a fixed matching.
The second computes the alternating count of a comparison class. -/
namespace SignedExtension
open Finset
variable {α : Type*} [DecidableEq α]

theorem pair (B : Finset α) (i : α) (hi : i ∈ B) (g : Finset α → ℤ)
    (agree : ∀ A ⊆ B.erase i, g (insert i A) = -g A) :
    ∑ A ∈ B.powerset, g A = 0 := by
  conv_lhs => lhs; rw [← insert_erase hi]
  rw [sum_powerset_insert (not_mem_erase i B) g]
  have h : (∑ A ∈ (B.erase i).powerset, g (insert i A)) =
      ∑ A ∈ (B.erase i).powerset, -g A := by
    apply sum_congr rfl
    exact fun A hA => agree A (mem_powerset.mp hA)
  rw [h, sum_neg_distrib, add_neg_cancel]

theorem marginal (B : Finset α) (i : α) (hi : i ∈ B) (f : Finset α → ℤ)
    (lift : ∀ A ⊆ B.erase i, f (insert i A) = f A) :
    ∑ A ∈ B.powerset.erase ∅, (-1 : ℤ)^(A.card + 1) * f A = f ∅ := by
  have h := pair B i hi (fun A => (-1 : ℤ)^(A.card + 1) * f A) (by
    intro A ha
    dsimp only
    rw [card_insert_of_not_mem (not_mem_mono ha (not_mem_erase i B)), lift A ha,
        pow_succ _ (A.card + 1)]
    ring)
  rw [← add_sum_erase _ _ (mem_powerset.mpr (empty_subset B))] at h
  simpa using eq_neg_of_add_eq_zero_right h

/-- If F(P minus A) has its inductive value for every nonempty subset
of minima, the negatively signed first-block recurrence gives F(P). -/
theorem history (B : Finset α) (hb : B.Nonempty) (n : ℕ) (hn : B.card ≤ n)
    (f : Finset α → ℤ)
    (ih : ∀ A ∈ B.powerset.erase ∅, f A = (-1 : ℤ)^(n-A.card)) :
    -(∑ A ∈ B.powerset.erase ∅, f A) = (-1 : ℤ)^n := by
  obtain ⟨i, hi⟩ := hb
  have h := pair B i hi (fun A => (-1 : ℤ)^(n-A.card)) (by
    intro A ha
    dsimp only
    have hsize := card_le_card ha
    rw [card_erase_of_mem hi] at hsize
    have hpos := card_pos.mpr (show B.Nonempty from ⟨i, hi⟩)
    rw [card_insert_of_not_mem (not_mem_mono ha (not_mem_erase i B))]
    have hpow := pow_succ (-1 : ℤ) (n-(A.card+1))
    rw [show n-(A.card+1)+1 = n-A.card by omega] at hpow
    rw [hpow]
    ring)
  rw [← add_sum_erase _ _ (mem_powerset.mpr (empty_subset B))] at h
  rw [sum_congr rfl ih]
  simpa using (eq_neg_of_add_eq_zero_left h).symm

#print axioms pair
#print axioms marginal
#print axioms history
end SignedExtension
