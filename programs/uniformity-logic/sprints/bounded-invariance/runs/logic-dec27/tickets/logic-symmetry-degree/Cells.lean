import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin

namespace Subcubic

variable {C V : Type} [Fintype C] [Fintype V]

-- C indexes distinct certified cells and Fin c numbers either half.
-- truePoint lists the vertices voting true, without repetitions.
theorem cover {c : ℕ} {B : Type} [Fintype B]
    (cell : C × Bool × Fin c → V) (separate : Function.Injective cell)
    (truePoint : B → V) (different : Function.Injective truePoint)
    (address : B → C × Fin c)
    (tail : ∀ b, truePoint b = cell ((address b).1, true, (address b).2)) :
    2 * Fintype.card B ≤ Fintype.card V ∧
    (2 * Fintype.card B = Fintype.card V →
      Function.Surjective cell ∧ Function.Surjective address) := by
  have hi : Function.Injective address := by
    intro x y eq
    apply different
    rw [tail, tail y, eq]
  have x := Fintype.card_le_of_injective cell separate
  have y := Fintype.card_le_of_injective address hi
  rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_bool, Fintype.card_fin,
    ← Nat.mul_assoc, Nat.mul_comm (Fintype.card C) 2, Nat.mul_assoc] at x
  rw [Fintype.card_prod, Fintype.card_fin] at y
  constructor
  · omega
  intro sharp
  constructor
  · apply ((Fintype.bijective_iff_injective_and_card cell).mpr ⟨separate, ?_⟩).2
    rw [Fintype.card_prod, Fintype.card_prod, Fintype.card_bool, Fintype.card_fin,
      ← Nat.mul_assoc, Nat.mul_comm (Fintype.card C) 2, Nat.mul_assoc]
    omega
  · apply ((Fintype.bijective_iff_injective_and_card address).mpr ⟨hi, ?_⟩).2
    rw [Fintype.card_prod, Fintype.card_fin]
    omega

#print axioms cover
end Subcubic
