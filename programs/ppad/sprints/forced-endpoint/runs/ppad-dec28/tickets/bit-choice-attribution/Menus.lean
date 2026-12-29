import Pooling

/- Unlike the single-token guarantee, a different token can succeed at
each position. Only a fraction of positions need a successful token. -/
namespace ChoiceAttribution
open Finset

variable {Word Position Symbol Token : Type} [DecidableEq Symbol]

theorem position_menus (E : Finset Word) (P G : Finset Position)
    (J R B L : ℕ) (ne : E.Nonempty) (bound : E.card ≤ R)
    (sub : G ⊆ P) (many : P.card ≤ J * G.card)
    (f : Position → Word → Symbol)
    (menu : Position → Finset Token)
    (short : Position → Token → Finset Symbol)
    (width : ∀ i ∈ P, (menu i).card ≤ B)
    (length : ∀ i ∈ P, ∀ a ∈ menu i, (short i a).card ≤ L)
    (good : ∀ i ∈ G, ∃ a ∈ menu i, ∃ x ∈ E, f i x ∈ short i a) :
    let U := fun i => (menu i).biUnion (short i)
    (∀ i ∈ P, (U i).card ≤ B * L) ∧
      ∃ x ∈ E, P.card ≤ (J * R) * hits P f U x := by
  let U := fun i => (menu i).biUnion (short i)
  constructor
  · intro i hi
    exact (card_biUnion_le_card_mul (menu i) (short i) L (length i hi)).trans
      (Nat.mul_le_mul_right L (width i hi))
  · have per : ∀ i ∈ G, ∃ x ∈ E, f i x ∈ U i := by
      intro i hi
      obtain ⟨a, ha, x, hx, hit⟩ := good i hi
      exact ⟨x, hx, mem_biUnion.mpr ⟨a, ha, hit⟩⟩
    obtain ⟨x, hx, enough⟩ := frequent E G R ne bound f U per
    have mono : hits G f U x ≤ hits P f U x := by
      unfold hits
      exact sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => Nat.zero_le _)
    refine ⟨x, hx, ?_⟩
    calc
      P.card ≤ J * G.card := many
      _ ≤ J * (R * hits P f U x) :=
        Nat.mul_le_mul_left J (enough.trans (Nat.mul_le_mul_left R mono))
      _ = (J * R) * hits P f U x := (Nat.mul_assoc _ _ _).symm

#print axioms position_menus
end ChoiceAttribution
