import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Isolation in the triangular pyramid. The two successor positions
of i have indices i and i+1. Missing successors must be marked. -/
namespace Paths
open Finset

def children (S : Finset ℕ) := S ∪ S.image Nat.succ

theorem growth (S : Finset ℕ) (hne : S.Nonempty) :
    S.card + 1 ≤ (children S).card := by
  let v := S.max' hne
  have hn : v+1 ∉ S := by
    intro h
    have : v+1 ≤ v := le_max' S (v+1) h
    omega
  rw [← card_insert_of_not_mem hn]
  apply card_le_card
  intro i hi
  rcases mem_insert.mp hi with rfl | h
  · exact mem_union_right _ (mem_image_of_mem Nat.succ (max'_mem _ hne))
  · exact mem_union_left _ h

theorem next (S T M : Finset ℕ) (hne : S.Nonempty) (stop : children S ⊆ T ∪ M) :
    S.card + 1 ≤ T.card + M.card :=
  (growth S hne).trans ((card_le_card stop).trans (card_union_le T M))

theorem reach (A M : ℕ → Finset ℕ) (k : ℕ)
    (root : (A 0).card = 1)
    (openPath : ∀ i < k, (A i).Nonempty)
    (stop : ∀ i < k, children (A i) ⊆ A (i+1) ∪ M i) :
    k + 1 ≤ (A k).card + ∑ i ∈ range k, (M i).card := by
  induction k with
  | zero => simp [root]
  | succ k ih =>
    have prev := ih (fun i h => openPath i (by omega)) (fun i h => stop i (by omega))
    have step := next _ _ _ (openPath k (by omega)) (stop k (by omega))
    rw [sum_range_succ]
    omega

theorem isolate (A M : ℕ → Finset ℕ) (k : ℕ)
    (root : (A 0).card = 1)
    (openPath : ∀ i < k, (A i).Nonempty)
    (stop : ∀ i < k, children (A i) ⊆ A (i+1) ∪ M i)
    (uniqueLeaf : (A k).card = 1) :
    k ≤ ∑ i ∈ range k, (M i).card := by
  have bound := reach A M k root openPath stop
  omega

#print axioms growth
#print axioms next
#print axioms reach
#print axioms isolate

end Paths
