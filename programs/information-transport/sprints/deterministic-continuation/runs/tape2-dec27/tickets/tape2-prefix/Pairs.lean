import Mathlib.Logic.Equiv.Defs

/- Fix one low column. Labelling the rows by seed coordinates is
   bijective in every aligned window. Keep can omit rows only in the
   last window, and is identically true in all earlier windows. -/
namespace PrefixPairs

variable {Row Key : Type} (last : ℕ) (label : ℕ → Row ≃ Key)
    (keep : Row → Prop) (data : ℕ → Row → Bool)

def checks : Prop :=
  ∀ i, i < last → ∀ x, i + 1 < last ∨ keep x →
    data (i + 1) x = data i ((label i).symm (label (i + 1) x))

def generated : Prop :=
  ∃ seed : Key → Bool, ∀ i, i ≤ last → ∀ x, i < last ∨ keep x →
    data i x = seed (label i x)

/-- Adjacent checks characterize the projection after deleting
    the indicated last-window entries, without constraints elsewhere. -/
theorem exactTest : checks last label keep data ↔ generated last label keep data := by
  constructor
  · intro h
    refine ⟨fun y => data 0 ((label 0).symm y), ?_⟩
    intro i
    induction i with
    | zero =>
      intro _ x _
      simp
    | succ i ih =>
      intro le x alive
      have lt : i < last := le
      rw [h i lt x alive, ih (Nat.le_of_lt lt) _ (Or.inl lt)]
      simp
  · rintro ⟨seed, h⟩ i lt x alive
    rw [h (i + 1) lt x alive, h i (Nat.le_of_lt lt) _ (Or.inl lt)]
    simp

#print axioms exactTest
end PrefixPairs
