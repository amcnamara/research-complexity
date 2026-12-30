import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators

/-! Counting after deleting constant backward coefficients in (9).
The index set X combines a matrix row with a column.
Tag 0 is a persistent tie, 1 is positive and 2 is negative. -/

namespace OrderSpan

theorem deleteConstant {A G X : Type*} [Fintype A] [Fintype G]
    (keep : Finset G) (M : A → X → ℝ) (inj : Function.Injective M)
    (tag : A → G → Fin 3) (U U' V V' : A → G → X → ℝ)
    (cross : ∀ a b x, M a x - M b x =
      ∑ g, (V b g x * U a g x + V' b g x * U' a g x))
    (left : ∀ a g x, tag a g ≠ 1 → U a g x = 0)
    (right : ∀ a g x, tag a g ≠ 2 → U' a g x = 0)
    (pos : ∀ a g x, tag a g = 1 → V a g x = 0)
    (neg : ∀ a g x, tag a g = 2 → V' a g x = 0)
    (drop : ∀ a b g, g ∉ keep → ∀ x, V a g x = V b g x ∧ V' a g x = V' b g x) :
    Fintype.card A ≤ 3 ^ keep.card := by
  classical
  let code : A → (↥keep → Fin 3) := fun a g => tag a g
  have faithful : Function.Injective code := by
    intro a b h
    apply inj
    funext x
    apply sub_eq_zero.mp
    rw [cross]
    apply Finset.sum_eq_zero
    intro g _
    have kill : ∀ z, tag a g = tag z g →
        V z g x * U a g x + V' z g x * U' a g x = 0 := by
      intro z hz
      have h₁ : V z g x * U a g x = 0 := by
        by_cases hpos : tag a g = 1
        · rw [pos z g x (hz.symm.trans hpos), zero_mul]
        · rw [left a g x hpos, mul_zero]
      have h₂ : V' z g x * U' a g x = 0 := by
        by_cases hneg : tag a g = 2
        · rw [neg z g x (hz.symm.trans hneg), zero_mul]
        · rw [right a g x hneg, mul_zero]
      rw [h₁, h₂, zero_add]
    by_cases hg : g ∈ keep
    · exact kill b (congrFun h ⟨g, hg⟩)
    · obtain ⟨h₁, h₂⟩ := drop b a g hg x
      rw [h₁, h₂]
      exact kill a rfl
  simpa only [Fintype.card_fun, Fintype.card_fin, Fintype.card_coe]
    using Fintype.card_le_of_injective code faithful

/-- Apply with (r,d) equal to (m+1,s*q) or (2,s*m). -/
theorem countWords (r d l : ℕ) (h : Fintype.card (Fin d → Fin r) ≤ 3 ^ l) :
    r ^ d ≤ 3 ^ l := by
  simpa only [Fintype.card_fun, Fintype.card_fin] using h

#print axioms deleteConstant
#print axioms countWords

end OrderSpan
