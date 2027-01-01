import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Sections

-- A generic reading is nonzero on each exceptional zero-mass ray.
theorem routes (m p f a b : ℝ) (sep : a < b)
    (generic : m = 0 → f ≠ 0) :
    m < 0 ∨ p < 0 ∨ 0 < f-a*m ∨ 0 < b*m-f := by
  by_cases hn : m < 0
  · exact Or.inl hn
  by_cases h : m = 0
  · have ne := generic h
    rcases lt_or_gt_of_ne ne with n | n
    · exact Or.inr (Or.inr (Or.inr (by rw [h, mul_zero]; linarith)))
    · exact Or.inr (Or.inr (Or.inl (by rw [h, mul_zero]; linarith)))
  have ht : 0 < m := lt_of_le_of_ne (le_of_not_gt hn) (Ne.symm h)
  rcases lt_or_ge (a*m) f with lo | hi
  · exact Or.inr (Or.inr (Or.inl (by linarith)))
  · exact Or.inr (Or.inr (Or.inr (by linarith [mul_lt_mul_of_pos_right sep ht])))

-- All the varying interval decisions agree in the chosen chamber.
-- Selection of the upper pair endpoint is separately allowed at p = 0.
theorem endpoint (h p x y : ℝ)
    (x0 : |h| + |4*h-5*p| < x)
    (y0 : |h| + |4*h-5*p| < y) :
    0 < x ∧ -h-x-y < 0 ∧ 0 < 4*h+x-5*p ∧ 4*h-x-5*p < 0 := by
  have h1 := abs_nonneg h
  have h2 := abs_nonneg (4*h-5*p)
  have h3 := neg_le_abs h
  have h4 := neg_le_abs (4*h-5*p)
  have h5 := le_abs_self (4*h-5*p)
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

-- Pull back the two sections. The avoidance hypotheses are for the
-- entire translated bad face, with no promise of unique maximizers.
theorem pullback {V J : Type} [Add V] (U P R₁ R₂ tests : V → Prop)
    (B : J → V → Prop) (J₁ J₂ : J → Prop) (z₁ z₂ : V)
    (prior : ∀ x, U x → P x) (good : ∀ x, U x → tests x)
    (keep₁ : ∀ x, U x → R₁ (x+z₁)) (keep₂ : ∀ x, U x → R₂ (x+z₂))
    (avoid₁ : ∀ j, J₁ j → ∀ x, B j x → ¬R₁ (x+z₁))
    (avoid₂ : ∀ j, J₂ j → ∀ x, B j x → ¬R₂ (x+z₂))
    (cover : ∀ j x, B j x → tests x → J₁ j ∨ J₂ j) :
    let R := fun x => P x ∧ tests x ∧ R₁ (x+z₁) ∧ R₂ (x+z₂)
    (∀ x, U x → R x) ∧ (∀ j x, B j x → ¬ R x) := by
  refine ⟨fun x hx => ⟨prior x hx, good x hx, keep₁ x hx, keep₂ x hx⟩, ?_⟩
  intro j x bad h
  rcases cover j x bad h.2.1 with i | i
  · exact avoid₁ j i x bad h.2.2.1
  · exact avoid₂ j i x bad h.2.2.2

#print axioms routes
#print axioms endpoint
#print axioms pullback
end Sections
