import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SharedSources

noncomputable def upper (a b p r : ℝ) := max (max a (p-r)) (max b (p-r))

noncomputable def capped (a b p r : ℝ) := min (upper a b p r) (p+r)

/-- The upper branch keeps the true maximum even after lowering p. -/
theorem keep {a b p r : ℝ} (hp : p ≤ max a b) (hr : 0 ≤ r) :
    upper a b p r = max a b := by
  have low : p-r ≤ max a b := by linarith
  apply le_antisymm
  · exact max_le (max_le (le_max_left _ _) low) (max_le (le_max_right _ _) low)
  · exact max_le ((le_max_left _ _).trans (le_max_left _ _))
      ((le_max_left _ _).trans (le_max_right _ _))

theorem agree (a b : ℝ) {r : ℝ} (hr : 0 ≤ r) :
    capped a b (max a b) r = max a b := by
  unfold capped
  rw [keep le_rfl hr, min_eq_left (by linarith : max a b ≤ max a b + r)]

/-- At positive radius, any winning branch reads its own slot strictly. -/
theorem bypass {x m r : ℝ} (pos : 0 < r) (hx : x ≤ m)
    (win : m ≤ max x (m-r)) :
    x = m ∧ m-r < x ∧ m < m+r := by
  have h : m ≤ x := (le_max_iff.mp win).resolve_right (by linarith)
  exact ⟨le_antisymm hx h, by linarith, by linarith⟩

/-- The cap reproduces a fixed-slot error up to at most r. -/
theorem afterFix {a b p r : ℝ} (hp : p ≤ max a b) (hr : 0 ≤ r) :
    p ≤ capped a b p r ∧ capped a b p r ≤ p+r := by
  unfold capped
  rw [keep hp hr]
  exact ⟨le_min hp (by linarith), min_le_right _ _⟩

#print axioms keep
#print axioms agree
#print axioms bypass
#print axioms afterFix
end SharedSources
