import Mathlib.Algebra.Polynomial.Roots

/- The single-prefix test of levels.md. A fixed comparison word can be
   discarded on a structural failure or confined to a root set. -/
namespace Levels
open Finset Polynomial

variable {ι Prefix 𝔽 : Type} [Field 𝔽]

theorem rootBound (I : Finset ι) (point : ι → 𝔽)
    (distinct : Function.Injective point) (p : 𝔽[X]) (hp : p ≠ 0)
    (hide : ∀ i ∈ I, p.eval (point i) = 0) :
    I.card ≤ p.natDegree := by
  classical
  rw [← card_image_of_injective I distinct]
  apply Polynomial.card_le_degree_of_subset_roots
  intro x hx
  obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
  exact (Polynomial.mem_roots hp).mpr (hide i hi)

/-- 'matches i y' asks that y give the tested messages on column i.
    'yes' may be any label law. Require both conditions on the same word. -/
theorem distinctReferences (I : Finset ι) (D : Finset Prefix) (x : Prefix)
    (yes matchesOn : ι → Prefix → Prop)
    (point : ι → 𝔽) (distinct : Function.Injective point)
    (r : ℕ) (no : ∀ i ∈ I, ¬yes i x)
    (comparison : ∀ y ∈ D, y ≠ x →
      (∀ i ∈ I, ¬matchesOn i y) ∨
      ∃ p : 𝔽[X], p ≠ 0 ∧ p.natDegree ≤ r ∧
        ∀ i ∈ I, matchesOn i y → p.eval (point i) = 0)
    (all : ∀ i ∈ I, ∃ y ∈ D, yes i y ∧ matchesOn i y) :
    I.card ≤ D.card * r := by
  classical
  let visible (y : Prefix) := I.filter fun i => yes i y ∧ matchesOn i y
  have cap (y : Prefix) (hy : y ∈ D) : (visible y).card ≤ r := by
    by_cases eq : y = x
    · subst y
      have empty : visible x = ∅ := by
        ext i
        simp only [Finset.not_mem_empty, iff_false]
        intro h
        obtain ⟨hi, yi, _⟩ := mem_filter.mp h
        exact no i hi yi
      simp [empty]
    rcases comparison y hy eq with bad | ⟨p, hp, deg, hide⟩
    · have empty : visible y = ∅ := by
        ext i
        simp only [Finset.not_mem_empty, iff_false]
        intro h
        obtain ⟨hi, _, mi⟩ := mem_filter.mp h
        exact bad i hi mi
      simp [empty]
    · refine (rootBound (visible y) point distinct p hp ?_).trans deg
      intro i hi
      obtain ⟨mem, _, mi⟩ := mem_filter.mp hi
      exact hide i mem mi
  have incl : I ⊆ D.biUnion visible := by
    intro i hi
    obtain ⟨y, hy, yi, mi⟩ := all i hi
    exact mem_biUnion.mpr ⟨y, hy, mem_filter.mpr ⟨hi, yi, mi⟩⟩
  calc
    _ ≤ (D.biUnion visible).card := card_le_card incl
    _ ≤ ∑ y ∈ D, (visible y).card := card_biUnion_le
    _ ≤ ∑ _y ∈ D, r := sum_le_sum cap
    _ = _ := by simp

#print axioms rootBound
#print axioms distinctReferences

end Levels
