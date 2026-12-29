import Mathlib.Tactic

namespace LiftThree.Guard.Pooling

/-- All owners with a chosen first zero in the same total order:
    the earliest chosen zero sees every other owner firing. -/
theorem early {α β : Type} [LinearOrder α] [DecidableEq β]
    (S : Finset α) (f : α → β) (veto : α → Finset β) (r : ℕ)
    (silent : ∀ x ∈ S, f x ∉ veto x)
    (before : ∀ x ∈ S, ∀ y ∈ S, x < y → f y ∈ veto x)
    (bound : ∀ x ∈ S, (veto x).card < r) : S.card ≤ r := by
  by_cases h : S.Nonempty
  · let t := S.min' h
    have ht : t ∈ S := Finset.min'_mem S h
    have hi : Set.InjOn f (↑S : Set α) := by
      intro x hx y hy eq
      rcases lt_trichotomy x y with a | a | a
      · exact False.elim (silent x hx (eq.symm ▸ before x hx y hy a))
      · exact a
      · exact False.elim (silent y hy (eq ▸ before y hy x hx a))
    have hs : S.image f ⊆ insert (f t) (veto t) := by
      intro b hb
      obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hb
      rcases lt_or_eq_of_le (show t ≤ y from Finset.min'_le S y hy) with l | e
      · exact Finset.mem_insert_of_mem (before t ht y hy l)
      · exact Finset.mem_insert.mpr (Or.inl (congrArg f e.symm))
    have hc := Finset.card_le_card hs
    rw [Finset.card_image_of_injOn hi, Finset.card_insert_of_not_mem (silent t ht)] at hc
    exact hc.trans (bound t ht)
  · simp [Finset.not_nonempty_iff_eq_empty.mp h]

/-- A local veto clipped by both lower guards. -/
def fires (i j x y : ℕ) : Prop :=
  i ≤ x ∧ j ≤ y ∧ (i < x ∨ j < y)

/-- Antidiagonals do not interfere, and a later diagonal at distance d
    interferes in only d+1 consecutive positions. -/
theorem interval (i j x y d : ℕ) (h : x+y = i+j+d) :
    fires i j x y ↔ 0 < d ∧ i ≤ x ∧ x ≤ i+d := by
  unfold fires
  omega

/-- Combining the bad mass of many candidates with the allowed errors. -/
theorem error (α p neg fee : ℝ)
    (coverage : α ≤ p + 2*neg + fee) (budget : neg ≤ α/8) :
    3*α/4 ≤ p + fee := by
  linarith

/-- If a minimal zero p lies neither first by row nor first by column,
    the upper set needs at least three distinct minimal generators.
    The two other generators may be anywhere below their witnesses. -/
theorem first_axis (free minimal : ℕ → ℕ → Prop)
    (supply : ∀ x y, free x y → ∃ u v, minimal u v ∧ u ≤ x ∧ v ≤ y)
    (limit : ∀ i j u v x y, minimal i j → minimal u v → minimal x y →
      (i = u ∧ j = v) ∨ (i = x ∧ j = y) ∨ (u = x ∧ v = y))
    (i j : ℕ) (hp : minimal i j)
    (first : ∀ u v, minimal u v → u ≤ i → v ≤ j → u = i ∧ v = j) :
    (∀ x y, free x y → i ≤ x) ∨ (∀ x y, free x y → j ≤ y) := by
  by_contra! h
  obtain ⟨⟨x, y, hxy, hx⟩, ⟨r, s, hrs, hs⟩⟩ := h
  obtain ⟨u, v, hu, ux, _⟩ := supply x y hxy
  obtain ⟨w, z, hw, _, zs⟩ := supply r s hrs
  rcases limit i j u v w z hp hu hw with h₀ | h₀ | ⟨rfl, rfl⟩
  · omega
  · omega
  · have hh := first u v hu (by omega) (by omega)
    omega

/-- The three allowed products of a masked singleton veto. -/
theorem three (i j x y : ℕ) :
    ¬ fires i j x y ↔ x < i ∨ y < j ∨ (x ≤ i ∧ y ≤ j) := by
  unfold fires
  omega

#print axioms first_axis
#print axioms three

#print axioms early
#print axioms interval
#print axioms error

end LiftThree.Guard.Pooling
