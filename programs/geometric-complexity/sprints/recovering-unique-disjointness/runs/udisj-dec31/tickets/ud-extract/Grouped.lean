import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.BigOperators

namespace UdisjExtract

/-- Rows are indexed by Option R, with none representing the empty set.
    Every group has its own column functions on the complete column set. -/
theorem grouped {G I R B : Type} [Fintype G] [Fintype I]
    (group : R → G) (u : R → I → ℝ) (v : G → I → B → ℝ)
    (hu : ∀ r i, 0 ≤ u r i) (hv : ∀ g i b, 0 ≤ v g i b)
    (ρ : ℝ) (hρ : 1 ≤ ρ) (δ : R → ℝ) (hd : ∀ r, δ r ≤ ρ - 1)
    (level : R → B → ℕ)
    (h : ∀ r b, level r b ≤ 1 →
      ∑ i, u r i * v (group r) i b = (1 - (level r b : ℝ))^2 + δ r) :
    ∃ (U : Option R → Option (G × I) → ℝ) (V : Option (G × I) → B → ℝ),
       (∀ r j, 0 ≤ U r j) ∧ (∀ j b, 0 ≤ V j b) ∧
       (∀ b, ∑ j, U none j * V j b = ρ) ∧
       (∀ r b, level r b ≤ 1 →
         ∑ j, U (some r) j * V j b = ρ - (level r b : ℝ)) ∧
       Fintype.card (Option (G × I)) = Fintype.card G * Fintype.card I + 1 := by
  classical
  let U : Option R → Option (G × I) → ℝ
    | none, none => ρ
    | none, some _ => 0
    | some r, none => ρ - 1 - δ r
    | some r, some (g, i) => if group r = g then u r i else 0
  let V : Option (G × I) → B → ℝ
    | none, _ => 1
    | some (g,i), b => v g i b
  refine ⟨U, V, ?_, ?_, ?_, ?_, by simp⟩
  · rintro (_ | r) (_ | ⟨g,i⟩)
    · exact le_trans zero_le_one hρ
    · exact le_rfl
    · exact sub_nonneg.mpr (hd r)
    · by_cases he : group r = g <;> simp [U, he, hu]
  · rintro (_ | ⟨g,i⟩) b
    · exact zero_le_one
    · exact hv g i b
  · intro b
    simp [Fintype.sum_option, U, V]
  · intro r b hb
    rw [Fintype.sum_option, Fintype.sum_prod_type]
    have step : (∑ g : G, ∑ i : I, U (some r) (some (g,i)) * V (some (g,i)) b)
        = (1 - (level r b : ℝ))^2 + δ r := by
      rw [Finset.sum_eq_single (group r)]
      · simpa [U, V] using h r b hb
      · intro g _ hg
        simp [U, Ne.symm hg]
      · simp
    rw [step]
    have hl : level r b = 0 ∨ level r b = 1 := by omega
    rcases hl with hl | hl <;> simp [U, V, hl]

#print axioms grouped

end UdisjExtract
