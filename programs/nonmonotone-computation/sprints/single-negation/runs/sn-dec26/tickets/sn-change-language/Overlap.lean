import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Fin
import Mathlib.Algebra.BigOperators.Group.List.Basic

/-!
Two different notions of intersection in the high moment. A touch refers
to a common point. The exponent of q counts exact duplicate labels.
-/
namespace ChangeLanguage.Overlap

open Finset

/-- Apply to the underlying point sets, ignoring requested values. -/
theorem twoOrders {h : ℕ} {X : Type} (points : Fin (2*h) → Set X)
    (noIsolate : ∀ i, ∃ j, j ≠ i ∧ (points i ∩ points j).Nonempty) :
    ∃ forward backward : Finset (Fin (2*h)),
      (∀ i ∈ forward, ∃ j, j < i ∧ (points i ∩ points j).Nonempty) ∧
      (∀ i ∈ backward, ∃ j, i < j ∧ (points i ∩ points j).Nonempty) ∧
      (h ≤ forward.card ∨ h ≤ backward.card) := by
  classical
  let F := univ.filter fun i => ∃ j, j < i ∧ (points i ∩ points j).Nonempty
  let B := univ.filter fun i => ∃ j, i < j ∧ (points i ∩ points j).Nonempty
  have cover : univ ⊆ F ∪ B := by
    intro i _
    obtain ⟨j, ne, hit⟩ := noIsolate i
    apply mem_union.mpr
    rcases lt_or_gt_of_ne ne with lt | gt
    · exact Or.inl (mem_filter.mpr ⟨mem_univ i, j, lt, hit⟩)
    · exact Or.inr (mem_filter.mpr ⟨mem_univ i, j, gt, hit⟩)
  refine ⟨F, B, fun i hi => (mem_filter.mp hi).2,
    fun i hi => (mem_filter.mp hi).2, ?_⟩
  have count := le_trans (card_le_card cover) (card_union_le F B)
  rw [card_univ, Fintype.card_fin] at count
  omega

variable {X : Type} [DecidableEq X]

def duplicates (old : Finset X) : List (Finset X) → ℕ
  | [] => 0
  | x :: xs => (old ∩ x).card + duplicates (old ∪ x) xs

def labels : List (Finset X) → Finset X
  | [] => ∅
  | a :: as => a ∪ labels as

/-- Apply to sets of point-value pairs in either order. -/
theorem telescope (old : Finset X) (xs : List (Finset X)) :
    duplicates old xs + (old ∪ labels xs).card =
      old.card + (xs.map Finset.card).sum := by
  induction xs generalizing old with
  | nil => simp [duplicates, labels]
  | cons x xs ih =>
    simp only [duplicates, labels, List.map_cons, List.sum_cons, ← Finset.union_assoc]
    have step := ih (old ∪ x)
    have count := Finset.card_union_add_card_inter old x
    omega

theorem reverse_labels (xs : List (Finset X)) :
    labels xs.reverse = labels xs := by
  have append (ys : List (Finset X)) (z : Finset X) :
      labels (ys ++ [z]) = labels ys ∪ z := by
    induction ys with
    | nil => simp [labels]
    | cons w ws ih => simp [labels, ih, Finset.union_assoc]
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.reverse_cons, append, ih, labels, Finset.union_comm]

theorem reverse_duplicates (old : Finset X) (xs : List (Finset X)) :
    duplicates old xs.reverse = duplicates old xs := by
  have eq := telescope old xs.reverse
  rw [reverse_labels, List.map_reverse, List.sum_reverse, ← telescope] at eq
  exact Nat.add_right_cancel eq

#print axioms twoOrders
#print axioms telescope
#print axioms reverse_duplicates
end ChangeLanguage.Overlap
