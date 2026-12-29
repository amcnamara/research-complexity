import Mathlib.Logic.Equiv.Basic
import Mathlib.Data.Nat.Basic

namespace OrderMixing

/-- At each step the trigger is the first unused name of its class in the
corresponding list. The earlier steps in decoding order have smaller rank.
For OR the rank decreases along the path, and for AND it increases. -/
def First {S I : Type} (step : S → Bool) (rank : S → ℕ) (pos : S → I → ℕ)
    (π : S ≃ I) : Prop :=
  ∀ i j, step i = step j → rank i ≤ rank j → i ≠ j → pos i (π i) < pos i (π j)

private theorem ahead {S I : Type} (step : S → Bool) (name : I → Bool)
    (rank : S → ℕ) (pos : S → I → ℕ) (π ρ : S ≃ I)
    (a : ∀ i, name (π i) = step i) (b : ∀ i, name (ρ i) = step i)
    (first : First step rank pos π) (i : S)
    (agree : ∀ j, rank j < rank i → π j = ρ j)
    (ne : π i ≠ ρ i) : pos i (π i) < pos i (ρ i) := by
  obtain ⟨j, e⟩ := π.surjective (ρ i)
  have same : step i = step j := by rw [← b i, ← a j, e]
  have distinct : i ≠ j := by
    intro h
    exact ne ((congrArg π h).trans e)
  have le : rank i ≤ rank j := by
    apply Nat.le_of_not_gt
    intro h
    exact distinct (ρ.injective ((e.symm).trans (agree j h)))
  rw [← e]
  exact first i j same le distinct

/-- The two marked sets and lists determine the entire permutation.
Missing entries in a list may be assigned a position after the last entry. -/
theorem markDecode {S I : Type} (step : S → Bool) (name : I → Bool)
    (rank : S → ℕ) (pos : S → I → ℕ) (π ρ : S ≃ I)
    (a : ∀ i, name (π i) = step i) (b : ∀ i, name (ρ i) = step i)
    (p : First step rank pos π) (q : First step rank pos ρ) : π = ρ := by
  have all : ∀ n : ℕ, ∀ i, rank i = n → π i = ρ i := by
    intro n
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro i hi
      have same : ∀ j, rank j < rank i → π j = ρ j := by
        intro j lt
        exact ih (rank j) (hi ▸ lt) j rfl
      by_contra ne
      exact (Nat.lt_asymm (ahead step name rank pos π ρ a b p i same ne))
        (ahead step name rank pos ρ π b a q i (fun j lt => (same j lt).symm) (Ne.symm ne))
  exact Equiv.ext (fun i => all _ i rfl)

#print axioms markDecode

end OrderMixing
