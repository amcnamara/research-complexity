import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Basic

/-! Closed face projection for a supplied vector of slacks. -/
namespace Blocks
open Finset
variable {J : Type*} [Fintype J] [DecidableEq J] {L : ℕ}

def complete (T : Finset (J × Fin L)) : Finset J :=
  univ.filter (fun j => ∀ i, (j,i) ∈ T)

theorem face_equiv (s : J → ℝ) (hs : ∀ j, 0 ≤ s j) (T : Finset (J × Fin L)) :
    (∃ u : J → Fin L → ℝ, (∀ j i, 0 ≤ u j i) ∧ (∀ j, ∑ i, u j i = s j) ∧
       ∀ j i, (j,i) ∈ T → u j i = 0) ↔ (∀ j ∈ complete T, s j = 0) := by
  constructor
  · rintro ⟨u, _, total, tight⟩ j hj
    rw [← total j]
    exact sum_eq_zero fun i _ => tight j i ((mem_filter.mp hj).2 i)
  intro hz
  have build (j : J) : ∃ a : Fin L → ℝ, (∀ i, 0 ≤ a i) ∧ (∑ i, a i) = s j ∧
      ∀ i, (j,i) ∈ T → a i = 0 := by
    by_cases all : ∀ i, (j,i) ∈ T
    · exact ⟨fun _ => 0, fun _ => le_rfl, by simp [hz j (mem_filter.mpr ⟨mem_univ _, all⟩)],
          fun _ _ => rfl⟩
    obtain ⟨p, hp⟩ := not_forall.mp all
    refine ⟨fun i => if p = i then s j else 0, ?_, ?_, ?_⟩
    · intro i
      dsimp only
      split
      · exact hs j
      · exact le_rfl
    · rw [sum_eq_single_of_mem p (mem_univ p)]
      · exact if_pos rfl
      · intro i _ ne
        exact if_neg (Ne.symm ne)
    · intro i hi
      exact if_neg (show p ≠ i from fun e => hp (e.symm ▸ hi))
  choose u hu using build
  exact ⟨u, fun j => (hu j).1, fun j => (hu j).2.1, fun j => (hu j).2.2⟩

theorem completed_cost (T : Finset (J × Fin L)) :
    (complete T).card * L ≤ T.card := by
  have sub : complete T ×ˢ (univ : Finset (Fin L)) ⊆ T := by
    rintro ⟨j,i⟩ h
    exact (mem_filter.mp (mem_product.mp h).1).2 i
  simpa using card_le_card sub

theorem whole_blocks (S : Finset J) (positive : 0 < L) :
    complete (S ×ˢ (univ : Finset (Fin L))) = S ∧
    (S ×ˢ (univ : Finset (Fin L))).card = S.card * L := by
  constructor
  · ext j
    simp only [complete, mem_filter, mem_univ, true_and, mem_product, and_true]
    exact ⟨fun h => h ⟨0, positive⟩, fun h _ => h⟩
  · simp

#print axioms face_equiv
#print axioms completed_cost
#print axioms whole_blocks
end Blocks
