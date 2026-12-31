import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith

namespace JointLayers

open Finset

/-- A move permutes the words by flipping a coordinate in an affine
    layer, chosen by the outside coordinates. Only hits from outside
    A (the active set) need to be covered. -/
theorem price {X J : Type*} [Fintype J] [DecidableEq X]
    (A B : Finset X) (move : J → X ≃ X) (w : J → ℚ)
    (nonnegative : ∀ j, 0 ≤ w j)
    (covers : ∀ x ∈ B, x ∉ A → 1 ≤ ∑ j, if move j x ∈ A then w j else 0) :
    (B.card : ℚ) ≤ (1 + ∑ j, w j) * A.card := by
  classical
  have per (j : J) :
      (∑ x ∈ B, if move j x ∈ A then w j else 0) ≤ w j * A.card := by
    have sub : (B.filter fun x => move j x ∈ A) ⊆ A.map (move j).symm.toEmbedding := by
      intro x hx
      exact mem_map.mpr ⟨_, (mem_filter.mp hx).2, (move j).symm_apply_apply x⟩
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
    apply mul_le_mul_of_nonneg_left _ (nonnegative j)
    have h := card_le_card sub
    rw [card_map] at h
    exact_mod_cast h
  have inside : (∑ x ∈ B, if x ∈ A then (1 : ℚ) else 0) ≤ A.card := by
    rw [sum_boole]
    have h : (B.filter fun x => x ∈ A) ⊆ A := fun _ hx => (mem_filter.mp hx).2
    exact_mod_cast card_le_card h
  have ones : (∑ _x ∈ B, (1 : ℚ)) ≤
      ∑ x ∈ B, ((if x ∈ A then 1 else 0) + ∑ j, if move j x ∈ A then w j else 0) := by
    apply sum_le_sum
    intro x hx
    split
    · refine le_add_of_nonneg_right (sum_nonneg fun j _ => ?_)
      split
      · exact nonnegative j
      · exact le_rfl
    · rename_i ha
      simpa using covers x hx ha
  rw [sum_const, nsmul_eq_mul, mul_one, sum_add_distrib, sum_comm] at ones
  rw [add_mul, one_mul, sum_mul]
  exact ones.trans (add_le_add inside (sum_le_sum fun j _ => per j))

#print axioms price

end JointLayers
