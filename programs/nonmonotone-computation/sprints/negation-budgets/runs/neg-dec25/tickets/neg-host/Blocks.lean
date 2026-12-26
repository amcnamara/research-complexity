import CslibFrontier.Computability.Circuit.Boolean.HalfCliqueMatching
import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.LowerBound
import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Graph.BlowUp

/-!
Expose the common finite witness used inside CF LowerBound.exists_hard_graph
before numbering. Provide the permutation that pairs all vertices, including
the links. Using it to renumber the right side makes the diagonal available
even if a prefix ends halfway through this component.
-/

open Cslib.CryptoNotes.MonotoneMatching
open Cslib.Circuits.Boolean.Signed

#print axioms exists_hard_graph
#print axioms degreeThree_lower_bound
#print axioms clique_negations
#print axioms halfClique_negations

namespace HostBlocks
variable {V : Type} {d : ℕ}

private def partner (f : Equiv.Perm V) :
    V × PathVertex d → V × PathVertex d
  | (v, .inl i) => Fin.cases (f v, .inl 0) (fun j => (v, .inr j)) i
  | (v, .inr j) => (v, .inl j.succ)

private theorem undo (f : Equiv.Perm V) :
    Function.LeftInverse (partner (d := d) f.symm) (partner f) := by
  rintro ⟨v, i | j⟩
  · cases i using Fin.cases with
    | zero => simp [partner]
    | succ j => simp [partner]
  · simp [partner]

def pairing (f : Equiv.Perm V) : Equiv.Perm (V × PathVertex d) :=
  ⟨partner f, partner f.symm, undo f, undo f.symm⟩

theorem paired (σ : Fin (d + 1) → Equiv.Perm V) (u : V × PathVertex d) :
    (u, pairing (σ 0) u) ∈ split σ Set.univ := by
  rcases u with ⟨v, i | j⟩
  · cases i using Fin.cases with
    | zero => exact ⟨⟨rfl, rfl⟩, trivial⟩
    | succ j => exact ⟨rfl, Or.inr rfl⟩
  · exact ⟨rfl, Or.inr rfl⟩

/-- One blueprint, then every sufficiently large torus. The final conjunct
retains a specified matching rather than an arbitrary existential one. -/
theorem common_blueprint :
    ∃ B : Blueprint, ∃ m₀ : ℕ, ∀ q : ℕ, ∀ [NeZero q], m₀ ≤ q ^ 2 →
      let σ := B.perms q
      let H := split σ Set.univ
      DegreeAtMost H 3 ∧ HardToSeparate H (2 ^ (2 * q ^ 2)) ∧
        ∀ u, (u, pairing (σ 0) u) ∈ H := by
  obtain ⟨t, ht, m₀, h⟩ := blowUp_hard (Fin 17 → Generator)
  let : NeZero t := ⟨ht.ne'⟩
  obtain ⟨B, lift⟩ := exists_blueprint
    (fun w : Fin 17 → Generator => (List.ofFn w).reverse) (Fin t)
  refine ⟨B, m₀, fun q _ hq => ⟨degreeAtMost_split _ _, ?_, paired _⟩⟩
  have card : Fintype.card (Torus q) = q ^ 2 := by simp [sq]
  have hard := h (Torus q) _ (expands_walk q) (card.symm ▸ hq)
  rw [card] at hard
  exact (lift q _ hard).split

#print axioms paired
#print axioms common_blueprint

end HostBlocks
