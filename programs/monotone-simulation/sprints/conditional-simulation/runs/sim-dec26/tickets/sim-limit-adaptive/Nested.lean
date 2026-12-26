import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Nested

/-- OR of nested tests selected by a comparison on the complementary prefix. -/
theorem nestedGate (T : ℕ → Prop) (P z : ℕ) (ok : z ≤ P)
    (nested : ∀ i j, i ≤ j → T j → T i) :
    (∃ s, s ≤ P ∧ P-s ≤ P-z ∧ T s) ↔ T z := by
  constructor
  · rintro ⟨s, le, sel, hit⟩
    exact nested z s (by omega) hit
  · exact fun h => ⟨z,ok,le_rfl,h⟩

/-- The next nested comparison preserves the binary search interval. -/
theorem split (T b d : ℕ) (lo : b*(2*d) ≤ T) (hi : T < (b+1)*(2*d)) :
    let b' := if b*(2*d)+d ≤ T then 2*b+1 else 2*b
    b'*d ≤ T ∧ T < (b'+1)*d := by
  dsimp
  have eq : b*(2*d) = 2*b*d := by rw [←Nat.mul_assoc, Nat.mul_comm b 2]
  rw [Nat.add_mul, Nat.one_mul, eq] at hi
  rw [eq] at lo ⊢
  split <;> simp only [Nat.add_mul, Nat.one_mul] <;> omega

/-- A common quantile that stays between adjacent tail probabilities
    keeps the synthetic bucket fixed even across a padded interval. -/
theorem plateau (F : ℕ → ℕ → ℝ) (a b j : ℕ) (u : ℝ)
    (inc : ∀ k x y, x ≤ y → F k x ≤ F k y)
    (gap : F (j+1) b < u ∧ u ≤ F j a) :
    ∀ w, a ≤ w → w ≤ b → u ≤ F j w ∧ ¬ u ≤ F (j+1) w := by
  intro w lo hi
  exact ⟨gap.2.trans (inc j a w lo), not_le.mpr ((inc (j+1) w b hi).trans_lt gap.1)⟩

/-- Strict mode uses the same special rank on either side of a word. -/
theorem jump (L : ℕ) (w : ℕ) (T : ℕ → Prop) (implements : ∀ x, T x ↔ L ≤ x)
    (D : ℕ) : (¬ T w ∧ T (w+D)) ↔ (w < L ∧ L ≤ w+D) := by
  rw [implements, implements]
  omega

#print axioms nestedGate
#print axioms split
#print axioms plateau
#print axioms jump

end Nested
