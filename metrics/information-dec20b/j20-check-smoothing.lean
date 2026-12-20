import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace TranscriptCheck
open Finset

/-- Separate the predictable affinity weights from the phase loss.
The second factor needs just the inverse moment, independently of the phase. -/
theorem decouple {Ω : Type*} [Fintype Ω] (p w H : Ω → ℝ)
    (hp : ∀ x, 0 ≤ p x) (hw : ∀ x, 0 < w x) :
    (∑ x, p x * H x)^2 ≤
      (∑ x, p x * H x^2 * w x) * ∑ x, p x / w x := by
  apply Finset.sum_sq_le_sum_mul_sum_of_sq_eq_mul
  · exact fun x _ => mul_nonneg (mul_nonneg (hp x) (sq_nonneg _)) (hw x).le
  · exact fun x _ => div_nonneg (hp x) (hw x).le
  · intro x _
    have h := (hw x).ne'
    field_simp
    ring

/-- Normalize the square-root likelihood increments on one step of a
conditioned path. Zero-probability symbols are already removed. -/
theorem advance {Ω : Type*} [Fintype Ω] (p r : Ω → ℝ) (a : ℝ)
    (ha : a = ∑ x, p x * r x) (h : a ≠ 0) :
    ∑ x, p x * (r x / a) = 1 := by
  simp_rw [div_eq_mul_inv, ← mul_assoc]
  rw [← Finset.sum_mul, ← ha, mul_inv_cancel₀ h]

#print axioms decouple
#print axioms advance
end TranscriptCheck
