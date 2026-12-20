import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CutMixture

/-- Bₙ approximates the complement of the entrywise root.
It is built from nonnegative monomials with total mass at most one. -/
noncomputable def B (x : ℝ) : ℕ → ℝ
| 0 => 0
| n+1 => (x + (B x n)^2)/2

theorem iteration (x b : ℝ) (hb : 0 ≤ b) (hu : b ≤ 1)
    (fp : 2*b = x + b^2) (n : ℕ) :
    0 ≤ B x n ∧ B x n ≤ b ∧ (n:ℝ) * (b-B x n)^2 ≤ 2 * B x n := by
  induction n with
  | zero => simp [B, hb]
  | succ n ih =>
    obtain ⟨hp, hle, hbudget⟩ := ih
    have h1 : B x (n+1) ≤ b := by
      rw [B]
      nlinarith only [fp, mul_nonneg (sub_nonneg.mpr hle) (add_nonneg hb hp)]
    have h2 : (b-B x n)^2 ≤ 2*(B x (n+1) - B x n) := by
      rw [B]
      nlinarith only [fp, mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hle)]
    have h3 : B x n ≤ B x (n+1) := by linarith only [h2, sq_nonneg (b-B x n)]
    have h4 : (b-B x (n+1))^2 ≤ (b-B x n)^2 := by
      nlinarith only [mul_nonneg (sub_nonneg.mpr h3)
        (add_nonneg (sub_nonneg.mpr hle) (sub_nonneg.mpr h1))]
    refine ⟨hp.trans h3, h1, ?_⟩
    rw [Nat.cast_succ]
    linarith only [h2, h4, hbudget, mul_le_mul_of_nonneg_left h4 (Nat.cast_nonneg (α := ℝ) n)]

#print axioms iteration
end CutMixture
