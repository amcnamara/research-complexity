import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Choose

/- A lower bound on a sufficient hypothesis of the fixed-family argument.
There is no assumption about which word sets can occur as endpoints. -/
namespace ChoiceGroups
open Finset

variable {W A : Type} [Fintype W] [Fintype A] [DecidableEq W]

/-- When each group has too few joint values, one pair per group
defeats every map, including maps used in a partial final group. -/
theorem collisions {b g R : ℕ} (f : Fin g → Fin b → W → A)
    (small : Fintype.card A ^ b < Fintype.card W)
    (room : g + g ≤ R) :
    ∃ E : Finset W, E.card ≤ R ∧
      ∀ i j, ¬ Set.InjOn (f i j) (↑E : Set W) := by
  have h (i : Fin g) : ∃ x y : W, x ≠ y ∧
      (fun j => f i j x) = (fun j => f i j y) := by
    apply Fintype.exists_ne_map_eq_of_card_lt (fun x j => f i j x)
    rw [Fintype.card_pi_const]
    exact small
  choose x y ne same using h
  refine ⟨univ.image x ∪ univ.image y, ?_, ?_⟩
  · have bx : (univ.image x).card ≤ g := by simpa using card_image_le (s := univ) (f := x)
    have by' : (univ.image y).card ≤ g := by simpa using card_image_le (s := univ) (f := y)
    exact (card_union_le _ _).trans ((Nat.add_le_add bx by').trans room)
  · intro i j inj
    apply ne i
    exact inj (mem_union_left _ (mem_image_of_mem x (mem_univ i)))
      (mem_union_right _ (mem_image_of_mem y (mem_univ i))) (congrFun (same i) j)

#print axioms collisions
end ChoiceGroups
