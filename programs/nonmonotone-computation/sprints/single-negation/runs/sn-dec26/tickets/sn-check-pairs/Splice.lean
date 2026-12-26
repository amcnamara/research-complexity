import Std

namespace PairsReview

/- One directed splice for the grid in review.md. A and B mark bank
   labels inside the reference and comparison proofs. C marks labels
   outside the comparison proof. L and R are the vertices exposed on
   the two sides of this splice. a and b are the edge values in the
   two original words. No condition is imposed on the reverse splice. -/
theorem directed {V I : Type} (L R : V → Prop) (u v : V)
    (A B C : I → Prop) (a b : Bool) (P Q G : Prop)
    (includes : ∀ i, B i → A i) (bank : ∀ i, B i ∨ C i)
    (crosses : L u ∧ ¬ L v)
    (port : P → ∀ t, L t ∨ R t)
    (clash : L u → R v → a ≠ b → Q)
    (forces : Q → (∀ i, A i ∨ C i) → G)
    (low : ¬ G) (trueSupport : P ∨ Q) : a = b := by
  have full (i : I) : A i ∨ C i := (bank i).imp (includes i) id
  have clear : ¬ Q := fun q => low (forces q full)
  have rv : R v := (port (trueSupport.resolve_right clear) v).resolve_left crosses.2
  by_cases h : a = b
  · exact h
  · exact False.elim (clear (clash crosses.1 rv h))

-- The adverse rectangle can be added as a positive disjunct Z. Here
-- f is evaluated on the routed word, not on the original input.
def target (P Q M f : Prop) := (P ∧ M ∨ Q) ∧ f

theorem redesign (P Q M f Z : Prop) [Decidable Q] (sound : Z → target P Q M f) :
    (Q ∧ f ∨ (¬(Q ∧ M) ∧ (target P Q M f ∨ Z))) ↔ target P Q M f := by
  constructor
  · rintro (⟨q, h⟩ | ⟨_, proof⟩)
    · exact ⟨Or.inr q, h⟩
    · exact proof.elim id sound
  · intro h
    by_cases q : Q
    · exact Or.inl ⟨q, h.2⟩
    · exact Or.inr ⟨fun g => q g.1, Or.inl h⟩

-- One pair of off-diagonal choices. The opposite mismatches imply
-- both a conflicting edge and an absent bank label.
theorem off_diagonal {I : Type} (S T : I → Prop)
    (l : ∃ i, S i ∧ ¬T i) (r : ∃ i, T i ∧ ¬S i)
    (Q : Prop) (edge : ∀ i, S i → ¬T i → Q) :
    Q ∧ ¬ (Q ∧ ∀ i, S i ∨ ¬T i) := by
  obtain ⟨i, si, nti⟩ := l
  obtain ⟨j, tj, nsj⟩ := r
  exact ⟨edge i si nti, fun h => (h.2 j).elim nsj (fun nt => nt tj)⟩

#print axioms directed
#print axioms redesign
#print axioms off_diagonal

end PairsReview
