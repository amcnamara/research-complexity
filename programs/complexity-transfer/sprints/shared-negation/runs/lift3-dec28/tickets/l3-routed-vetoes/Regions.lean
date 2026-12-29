import Mathlib.Tactic

namespace LiftThree.Guard.Regions

variable {V E : Type}

/-- Edges of a proposed cut still in the active induced graph. -/
noncomputable def visible (l r : E → V) (cut : Finset E) (alive : Set V) : Finset E := by
  classical
  exact cut.filter fun e => l e ∈ alive ∧ r e ∈ alive

theorem visible_mono (l r : E → V) (cut : Finset E) {A B : Set V}
    (sub : A ⊆ B) : visible l r cut A ⊆ visible l r cut B := by
  classical
  intro e he
  simp only [visible, Finset.mem_filter] at he ⊢
  exact ⟨he.1, sub he.2.1, sub he.2.2⟩

/-- Concurrent deletion certificates remain valid when processed
    sequentially, including overlapping proposed regions. -/
theorem later (l r : E → V) (cut : Finset E) {A B : Set V} (sub : A ⊆ B)
    (small : (visible l r cut B).card ≤ 1) :
    (visible l r cut A).card ≤ 1 :=
  (Finset.card_le_card (visible_mono l r cut sub)).trans small

/-- The logarithm of the table size suffices to recover the negative
    membership flag without counting that whole table in the score. -/
theorem omitted [DecidableEq E] (T : Finset E) (x : E) (d : ℕ) (size : T.card = 2^d) :
    (2^d ≤ (T.erase x).card) ↔ x ∉ T := by
  by_cases h : x ∈ T
  · have h' := Finset.card_erase_add_one h
    simp only [h, not_true_eq_false, iff_false]
    omega
  · have he : T.erase x = T := by
      ext y
      by_cases hxy : y = x
      · simp [hxy, h]
      · simp [hxy]
    simp [he, h, size]

/-- Flag cost at a branch of the surviving graph. -/
theorem cost (d k j : ℕ) (branch : 3 ≤ d) (proj : k ≤ d) (marks : j ≤ d) :
    1 + d + k + j ≤ 4*d ∧ d ≤ 3*(d-2) := by
  omega

#print axioms visible_mono
#print axioms later
#print axioms omitted
#print axioms cost

end LiftThree.Guard.Regions
