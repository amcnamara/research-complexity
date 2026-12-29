import Mathlib.Data.Fintype.Card

namespace Packing

variable {X Y J C : Type}

/-- Points in X are the upper assignments in one ball. Every distinct
    pair gives a common lower word and a collection of cells repeating
    opposite bits. A rejecting trial preserves both labels downwards.
    At least one of the selected cells must be a product there. -/
theorem bound [Fintype X] [Fintype J]
    (reject : J → X → Prop) (low : J → Y → Prop)
    (sub : Y → X → Prop) (good : J → Y → C → Prop)
    (upper : J → X → C → Bool → Bool → Prop)
    (lower : J → Y → C → Bool → Bool → Prop)
    (cover : ∀ x, ∃ j, reject j x)
    (persist : ∀ j x y, reject j x → sub y x → low j y)
    (retain : ∀ j x y c a b, sub y x → upper j x c a b → lower j y c a b)
    (productLaw : ∀ j y c a b d e, good j y c →
      lower j y c a b → lower j y c d e → lower j y c a e)
    (pair : ∀ j x z, x ≠ z → reject j x → reject j z →
      ∃ y, sub y x ∧ sub y z ∧ (low j y →
        ∃ c a b, good j y c ∧ a ≠ b ∧ upper j x c a a ∧ upper j z c b b ∧
          (∀ d e, lower j y c d e → d = e))) :
    Fintype.card X ≤ Fintype.card J := by
  let f : X → J := fun x => Classical.choose (cover x)
  have hit : ∀ x, reject (f x) x := fun x => Classical.choose_spec (cover x)
  apply Fintype.card_le_of_injective f
  intro x z eq
  by_contra ne
  have hz := hit z
  rw [← eq] at hz
  obtain ⟨y, hx, hzy, select⟩ := pair (f x) x z ne (hit x) hz
  obtain ⟨c, a, b, ok, diff, ha, hb, tie⟩ := select (persist _ _ _ (hit x) hx)
  exact diff (tie a b (productLaw _ _ _ a a b b ok
    (retain _ _ _ _ _ _ hx ha) (retain _ _ _ _ _ _ hzy hb)))

/-- Short padding activations fit below the upper word, restoring the
    lower affine rank and raw weight at the same time. -/
theorem joint (m j q h : ℕ) (data : h ≤ m) (room : h ≤ q - j)
    (le : j ≤ q) :
    j+h ≤ q ∧ m-h+(j+h) = m+j ∧ 4*(m-h)+4*(j+h) = 4*(m+j) := by omega

#print axioms bound
#print axioms joint
end Packing
