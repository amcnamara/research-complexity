import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset
open Finset

/-! Counting separating rows for the excluded-position relation. All finite
row indices are retained, so repeated and empty rectangles are allowed. -/

namespace CoverAudit
variable {R I U : Type*}

/-- A set of tests isolates each positive symbol against up to k negatives. -/
def Separates (k : ℕ) (A : Finset R) (J : Finset I) (hit : R → I → Prop) : Prop :=
  ∀ i ∈ J, ∀ S : Finset I, S ⊆ J → i ∉ S → #S ≤ k →
    ∃ a ∈ A, hit a i ∧ ∀ j ∈ S, ¬ hit a j

open scoped Classical in
private theorem thin {k : ℕ} {A : Finset R} {J : Finset I} {hit : R → I → Prop}
    (sep : Separates k A J hit)
    (few : ∀ i ∈ J, #(A.filter fun a => hit a i) ≤ k) : #J ≤ #A := by
  classical
  have own (i : ↥J) : ∃ a : ↥A, hit a i ∧ ∀ j : ↥J, hit a j → j = i := by
    by_contra! no
    let W := A.filter fun a => hit a i
    have other (a : ↥W) : ∃ j : ↥J, hit a j ∧ j ≠ i :=
      no ⟨a.val, (mem_filter.mp a.property).1⟩ (mem_filter.mp a.property).2
    choose pick present distinct using other
    let S := univ.image fun a : ↥W => (pick a).val
    have sub : S ⊆ J := by
      intro j hj
      obtain ⟨a, _, rfl⟩ := mem_image.mp hj
      exact (pick a).property
    have away : i.val ∉ S := by
      intro hi
      obtain ⟨a, _, e⟩ := mem_image.mp hi
      exact distinct a (Subtype.ext e)
    have size : #S ≤ k := by
      refine card_image_le.trans ?_
      rw [card_univ, Fintype.card_coe]
      exact few i i.property
    obtain ⟨r, hr, seen, miss⟩ := sep i i.property S sub away size
    let a : ↥W := ⟨r, mem_filter.mpr ⟨hr, seen⟩⟩
    exact miss (pick a) (mem_image.mpr ⟨a, mem_univ _, rfl⟩) (present a)
  choose row yes unique using own
  have inj : Function.Injective row := by
    intro i j e
    exact unique j i (e ▸ yes i)
  simpa only [Fintype.card_coe] using Fintype.card_le_of_injective row inj

/-- Either there are at least as many tests as symbols, or removing large
columns successively costs at least the triangular number of tests. -/
theorem rows {k : ℕ} {A : Finset R} {J : Finset I} {hit : R → I → Prop}
    (sep : Separates k A J hit) :
    #J ≤ #A ∨ (k+1)*(k+2) ≤ 2 * #A := by
  classical
  induction k generalizing A J with
  | zero =>
    rcases J.eq_empty_or_nonempty with h | ⟨i, hi⟩
    · exact Or.inl (by simp [h])
    obtain ⟨a, ha, _⟩ := sep i hi ∅ (empty_subset _) (by simp) (le_refl _)
    have := card_pos.mpr ⟨a, ha⟩
    right
    omega
  | succ k ih =>
    by_cases few : ∀ i ∈ J, #(A.filter fun a => hit a i) ≤ k+1
    · exact Or.inl (thin sep few)
    push_neg at few
    obtain ⟨i, hi, size⟩ := few
    let W := A.filter fun a => hit a i
    have next : Separates k (A \ W) (J.erase i) hit := by
      intro j hj S sub out small
      obtain ⟨ne, inside⟩ := mem_erase.mp hj
      have sub' := insert_subset hi (sub.trans (erase_subset i J))
      have away : j ∉ insert i S := by simp [ne, out]
      have bound := (card_insert_le i S).trans (Nat.succ_le_succ small)
      obtain ⟨a, ha, seen, avoids⟩ := sep j inside _ sub' away bound
      have keep : a ∉ W := fun h => avoids i (mem_insert_self _ _) (mem_filter.mp h).2
      exact ⟨a, mem_sdiff.mpr ⟨ha, keep⟩, seen,
        fun l hl => avoids l (mem_insert_of_mem hl)⟩
    have split : #(A \ W) + #W = #A := card_sdiff_add_card_eq_card (filter_subset _ _)
    change k + 1 < #W at size
    rcases ih next with step | step
    · rw [card_erase_of_mem hi] at step
      left
      omega
    · right
      nlinarith

/-- Fix one comparison label. The left and right predicates are otherwise
unrestricted. Completeness is tested only for questions in the alphabet. -/
def Complete (d : ℕ) (A : Finset R) (L : R → (U → I) → Prop)
    (Q : R → U → Finset I → Prop) : Prop :=
  ∀ a ∈ A, ∀ x v S, #S ≤ d → L a x → Q a v S → x v ∉ S

/-- Bound twice the number of rectangles. For every center, test each line
through that center. The row sets on these tests are pairwise disjoint. -/
theorem integral [Fintype U] [Fintype I] {d : ℕ} (hd : 2 ≤ d)
    (hn : d^2 ≤ Fintype.card I) (A : Finset R) (L : R → (U → I) → Prop)
    (Q : R → U → Finset I → Prop) (full : Complete d A L Q)
    (cover : ∀ x v S, #S ≤ d → x v ∉ S → ∃ a ∈ A, L a x ∧ Q a v S) :
    Fintype.card U * (d * (d+1)) ≤ 2 * #A := by
  classical
  have n : d * (d+1) ≤ 2 * (Fintype.card I - 1) := by
    have p : 1 ≤ Fintype.card I := by nlinarith
    have := Nat.sub_add_cancel p
    nlinarith [Nat.mul_le_mul_left d hd]
  have pos : 0 < Fintype.card I := by nlinarith
  let b : U → I := fun _ => Classical.choice (Fintype.card_pos_iff.mp pos)
  let pt (v : U) (i : I) := Function.update b v i
  let block (v : U) := A.filter fun a =>
    (∃ i, L a (pt v i)) ∧ ∃ S, #S ≤ d ∧ b v ∈ S ∧ Q a v S
  have dis : (↑(univ : Finset U) : Set U).PairwiseDisjoint block := by
    intro v _ w _ ne
    apply disjoint_left.mpr
    intro a ha hw
    obtain ⟨haA, _, S, size, mem, right⟩ := mem_filter.mp ha
    obtain ⟨i, left⟩ := (mem_filter.mp hw).2.1
    exact full a haA _ _ S size left right (by simpa [pt, ne] using mem)
  have many (v : U) : d * (d+1) ≤ 2 * #(block v) := by
    let J := (univ : Finset I).erase (b v)
    have sep : Separates (d-1) (block v) J (fun a i => L a (pt v i)) := by
      intro i hi S _ away small
      have ne : i ≠ b v := (mem_erase.mp hi).1
      have size : #(insert (b v) S) ≤ d :=
        (card_insert_le _ _).trans (by omega)
      obtain ⟨a, ha, l, r⟩ := cover (pt v i) v _ size (by simp [pt, ne, away])
      refine ⟨a, mem_filter.mpr ⟨ha, ⟨i, l⟩, _, size, mem_insert_self _ _, r⟩, l, ?_⟩
      intro j hj lj
      exact full a ha _ v _ size lj r (by simp [pt, hj])
    rcases rows sep with h | h
    · have j : #J = Fintype.card I - 1 := by
        rw [show J = univ.erase (b v) from rfl, card_erase_of_mem (mem_univ _), card_univ]
      omega
    · rwa [show d-1+2 = d+1 by omega, Nat.sub_add_cancel (by omega : 1 ≤ d)] at h
  calc
    _ = ∑ _ : U, d * (d+1) := by simp
    _ ≤ ∑ v : U, 2 * #(block v) := sum_le_sum fun v _ => many v
    _ = 2 * #(univ.biUnion block) := by rw [card_biUnion dis, mul_sum]
    _ ≤ _ := Nat.mul_le_mul_left _ (card_le_card (by
      intro a ha
      obtain ⟨v, _, h⟩ := mem_biUnion.mp ha
      exact (mem_filter.mp h).1))

#print axioms rows
#print axioms integral
end CoverAudit
