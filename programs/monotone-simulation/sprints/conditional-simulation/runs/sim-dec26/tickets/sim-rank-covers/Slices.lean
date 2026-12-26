import Std

/-! The skipped-rank induction and the two local clipping identities. -/
namespace CoverSlices

variable {X : Type}

theorem impossible (K W L : Nat) (r w : X → Nat) (good : Nat → X → Prop)
    (bound : ∀ x, r x < K)
    (start : ∃ x, good 0 x ∧ w x = W)
    (skip : ∀ i, i < K → ∀ x, good i x → w x = W + L*i → i < r x →
      ∃ z, good (i+1) z ∧ w z = w x + L ∧ r x ≤ r z)
    (force : ∀ i, i < K → ∀ x, good i x → w x = W + L*i → i = r x →
      ∃ z, good (i+1) z ∧ w z = w x + L ∧ r x < r z) :
    False := by
  have inv : ∀ i, i ≤ K → ∃ x, good i x ∧ w x = W + L*i ∧ i ≤ r x := by
    intro i
    induction i with
    | zero =>
      intro _
      obtain ⟨x, g, a⟩ := start
      exact ⟨x, g, by simpa using a, Nat.zero_le _⟩
    | succ i ih =>
      intro lt
      obtain ⟨x, g, a, h⟩ := ih (by omega)
      rcases Nat.eq_or_lt_of_le h with eq | gt
      · obtain ⟨z, gz, az, hz⟩ := force i lt x g a eq
        exact ⟨z, gz, by rw [az, a, Nat.mul_succ, Nat.add_assoc], by omega⟩
      · obtain ⟨z, gz, az, hz⟩ := skip i lt x g a gt
        exact ⟨z, gz, by rw [az, a, Nat.mul_succ, Nat.add_assoc], by omega⟩
  obtain ⟨x, _, _, h⟩ := inv K (Nat.le_refl _)
  exact Nat.not_lt_of_ge h (bound x)

theorem clip (i k : Nat) (test : Prop) :
    (i = k → test) → ((i ≤ k) ↔ (i+1 ≤ k ∨ (i ≤ k ∧ test))) := by
  intro yes
  constructor
  · intro h
    rcases Nat.eq_or_lt_of_le h with eq | lt
    · exact Or.inr ⟨h, yes eq⟩
    · exact Or.inl lt
  · rintro (lt | ⟨le, _⟩) <;> omega

theorem clipNo (i k : Nat) (test : Prop) :
    (i = k → ¬test) → ((i+1 ≤ k ∨ (i ≤ k ∧ test)) ↔ i+1 ≤ k) := by
  intro no
  constructor
  · rintro (lt | ⟨le, t⟩)
    · exact lt
    · have : i ≠ k := fun eq => no eq t
      omega
  · exact Or.inl

#print axioms impossible
#print axioms clip
#print axioms clipNo
end CoverSlices
