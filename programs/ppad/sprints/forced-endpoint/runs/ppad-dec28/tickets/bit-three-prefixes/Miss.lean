import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Card

/-!
Index words by a complementary pair and one orientation. This lemma
supplies the three distinct labels missed by the negative transcript.
-/
namespace ThreePrefixes

private theorem omitted {A : Type} [Fintype A] (s : Finset A)
    (h : s.card < Fintype.card A) : ∃ a, a ∉ s := by
  classical
  by_contra n
  have hsub : Finset.univ ⊆ s := by
    intro a _
    by_contra miss
    exact n ⟨a, miss⟩
  have le := Finset.card_le_card hsub
  rw [Finset.card_univ] at le
  exact (not_le_of_gt h) le

theorem missed_triple {A : Type} [Fintype A] (size : 1 < Fintype.card A)
    (guesses : Finset (Bool × A)) (h : guesses.card < Fintype.card A) :
    ∃ (p : A) (z : Bool × A),
      (false,p) ∉ guesses ∧ (true,p) ∉ guesses ∧ z ∉ guesses ∧
      z ≠ (false,p) ∧ z ≠ (true,p) := by
  classical
  obtain ⟨p, hp⟩ := omitted (guesses.image Prod.snd) (lt_of_le_of_lt Finset.card_image_le h)
  have room : (insert (false,p) (insert (true,p) guesses)).card <
      Fintype.card (Bool × A) := by
    rw [Fintype.card_prod, Fintype.card_bool]
    have t := Finset.card_insert_le (true,p) guesses
    have f := Finset.card_insert_le (false,p) (insert (true,p) guesses)
    omega
  obtain ⟨z, hz⟩ := omitted _ room
  simp only [Finset.mem_insert, not_or] at hz
  have avoid (b : Bool) : (b,p) ∉ guesses :=
    fun hbp => hp (Finset.mem_image_of_mem Prod.snd hbp)
  exact ⟨p, z, avoid false, avoid true, hz.2.2, hz.1, hz.2.1⟩

/-- Transport a complementary pair through repeated coordinates. -/
theorem diagonal {A I : Type} (lab : Bool × A → I → Bool)
    (opposite : ∀ p i, lab (true,p) i = !(lab (false,p) i))
    (p : A) (z : Bool × A) {i j : I}
    (joined : ∀ t, lab t i = lab t j) (a b : Bool) :
    (∃ t, (t = (false,p) ∨ t = (true,p) ∨ t = z) ∧ lab t i = a ∧ lab t j = b) ↔ a = b := by
  constructor
  · rintro ⟨t, _, h, k⟩
    exact h.symm.trans ((joined t).trans k)
  · rintro rfl
    by_cases h : lab (false,p) i = a
    · exact ⟨(false,p), Or.inl rfl, h, (joined _).symm.trans h⟩
    · have h' : lab (true,p) i = a := by
        rw [opposite]
        cases e : lab (false,p) i <;> cases a <;> simp_all
      exact ⟨(true,p), Or.inr (Or.inl rfl), h', (joined _).symm.trans h'⟩

#print axioms missed_triple
#print axioms diagonal
end ThreePrefixes
