import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Algebra.Group.Basic

/-! The rank maximization works with any nonnegative support cost.
The geometric application interprets the increment as lost rank.
Uniformity on non-hit cells follows from the second lemma. -/
namespace LengthBound
open Finset

theorem prune {A : Type} [Fintype A] [DecidableEq A]
    (rank : Finset A → ℕ) (r : ℕ) :
    ∃ S : Finset A, r * S.card ≤ rank S ∧
      ∀ J : Finset A, Disjoint S J → J.Nonempty →
        rank (S ∪ J) < rank S + r * J.card := by
  let value (S : Finset A) : ℤ := (rank S : ℤ) - ((r * S.card : ℕ) : ℤ)
  obtain ⟨M, _, top⟩ := exists_max_image univ value ⟨∅, mem_univ _⟩
  let best := univ.filter (fun S => value S = value M)
  have mem : M ∈ best := mem_filter.mpr ⟨mem_univ _, rfl⟩
  obtain ⟨S, hs, tie⟩ := exists_max_image best Finset.card ⟨M, mem⟩
  have hi : value S = value M := (mem_filter.mp hs).2
  refine ⟨S, ?_, ?_⟩
  · have lower := top ∅ (mem_univ _)
    rw [← hi] at lower
    simp only [value, card_empty, Nat.mul_zero] at lower
    omega
  · intro J dis alive
    have add := card_union_of_disjoint dis
    have pos := card_pos.mpr alive
    have strict : value (S ∪ J) < value M := by
      refine lt_of_le_of_ne (top _ (mem_univ _)) fun eq => ?_
      have sz := tie (S ∪ J) (mem_filter.mpr ⟨mem_univ _, eq⟩)
      omega
    rw [← hi] at strict
    simp only [value, add, Nat.mul_add] at strict
    omega

/-- In coordinates on a cell, a surjective linear difference map
makes every affine offset equally likely. The planted mass uses the
fiber at the offset cancelling the translation of the cell. -/
theorem uniform {X Y : Type} [AddCommGroup X] [AddCommGroup Y]
    [Fintype X] [Fintype Y] [DecidableEq Y]
    (f : X →+ Y) (onto : Function.Surjective f) (c : Y) :
    Fintype.card Y * Fintype.card {x : X // f x = c} = Fintype.card X := by
  choose g hg using onto
  let e : Y × {x : X // f x = c} ≃ X :=
    { toFun := fun a => a.2.val + g (a.1 - c)
      invFun := fun x => (f x, ⟨x - g (f x - c), by rw [map_sub, hg]; simp⟩)
      left_inv := by
        rintro ⟨y, x, hx⟩
        apply Prod.ext
        · change f (x + g (y - c)) = y
          rw [map_add, hx, hg, add_comm, sub_add_cancel]
        · apply Subtype.ext
          change x + g (y - c) - g (f (x + g (y - c)) - c) = x
          rw [map_add, hx, hg, add_comm c, sub_add_cancel, add_sub_cancel_right]
      right_inv := by
        intro x
        exact sub_add_cancel _ _ }
  rw [← Fintype.card_prod, Fintype.card_congr e]

end LengthBound
#print axioms LengthBound.prune
#print axioms LengthBound.uniform
