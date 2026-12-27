import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! A whole-cube partition of unity turns interpolation into a test for
nonmembership. The test is exact even outside the interpolation domain. -/
namespace SparseScore
open Finset
variable {X : Type}

def score (A : Finset X) (K : ℕ) (H dist : X → X → ℝ) (y : X) : ℝ :=
  K * ∑ a ∈ A, H a y ^ 2 * dist y a

theorem vanishes [DecidableEq X] (A : Finset X) (K : ℕ) (H dist : X → X → ℝ) (y : X)
    (on : y ∈ A) (diag : dist y y = 0)
    (interp : ∀ b ∈ A, ∀ a ∈ A, H a b = if a = b then 1 else 0) :
    score A K H dist y = 0 := by
  have z : ∑ a ∈ A, H a y ^ 2 * dist y a = 0 := by
    refine sum_eq_zero fun a ha => ?_
    rw [interp y on a ha]
    by_cases eq : a = y
    · subst a
      simp [diag]
    · simp [eq]
  simp [score, z]

theorem detects (A : Finset X) (K : ℕ) (H dist : X → X → ℝ) (y : X)
    (cap : A.card ≤ K) (out : y ∉ A)
    (unit : ∑ a ∈ A, H a y = 1)
    (sep : ∀ a ∈ A, y ≠ a → 1 ≤ dist y a) :
    1 ≤ score A K H dist y := by
  have cs : (∑ a ∈ A, H a y)^2 ≤ (A.card : ℝ) * ∑ a ∈ A, H a y ^ 2 :=
    sq_sum_le_card_mul_sum_sq
  rw [unit, one_pow] at cs
  apply cs.trans
  refine mul_le_mul (Nat.cast_le.mpr cap) ?_ (by positivity) (by positivity)
  refine sum_le_sum fun a ha => ?_
  have ne : y ≠ a := fun eq => out (eq.symm ▸ ha)
  exact le_mul_of_one_le_right (sq_nonneg _) (sep a ha ne)

/-- One imbalanced step of the extension. Indices are precisely those
where the current point differs from the majority string. -/
theorem correction {I : Type} (D : Finset I) (value base : ℝ)
    (diff : D.Nonempty) (rest : I → ℝ)
    (correct : ∀ i ∈ D, rest i = (value-base) / (2*D.card)) :
    base + 2 * (∑ i ∈ D, rest i) = value := by
  have h : (0 : ℝ) < D.card := by exact_mod_cast card_pos.mpr diff
  rw [sum_congr rfl correct, sum_const, nsmul_eq_mul, ← mul_assoc]
  rw [mul_div_cancel₀ _ (by positivity : (2:ℝ) * D.card ≠ 0)]
  linarith

end SparseScore
#print axioms SparseScore.vanishes
#print axioms SparseScore.detects
#print axioms SparseScore.correction
