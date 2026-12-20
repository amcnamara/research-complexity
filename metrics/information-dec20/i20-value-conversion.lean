import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

/-! The dual product argument uses only nonnegative observation/report
scores, already summed over states. The decoder can correlate both outputs
arbitrarily given the observation pair. -/
noncomputable section
namespace ValueConversion
open Finset
variable {Y W Z V S : Type} [Fintype Y] [Fintype W] [Fintype Z] [Fintype V] [Fintype S]

theorem productBound (a : Y → Z → ℝ) (b : W → V → ℝ)
    (u : Y → ℝ) (v : W → ℝ)
    (ha : ∀ y z, 0 ≤ a y z ∧ a y z ≤ u y)
    (hb : ∀ w t, 0 ≤ b w t ∧ b w t ≤ v w)
    (r : Y → W → Z → V → ℝ)
    (hr : ∀ y w z t, 0 ≤ r y w z t)
    (mass : ∀ y w, ∑ z, ∑ t, r y w z t = 1) :
    ∑ y, ∑ w, ∑ z, ∑ t, r y w z t * (a y z * b w t) ≤
      (∑ y, u y) * (∑ w, v w) := by
  rw [sum_mul]
  refine sum_le_sum fun y _ => ?_
  rw [mul_sum]
  refine sum_le_sum fun w _ => ?_
  calc
    _ ≤ ∑ z, ∑ t, r y w z t * (u y * v w) := by
      refine sum_le_sum fun z _ => sum_le_sum fun t _ => ?_
      apply mul_le_mul_of_nonneg_left _ (hr y w z t)
      exact mul_le_mul (ha y z).2 (hb w t).2 (hb w t).1
        ((ha y z).1.trans (ha y z).2)
    _ = u y * v w := by simp only [← sum_mul, mass, one_mul]

/-- A joint high-score event can have its mass estimated by domination
and a reference moment, without any conditional independence in c. -/
theorem tailBound (c q f : S → ℝ) (E : Finset S) (L b : ℝ)
    (hc : ∀ s, 0 ≤ c s) (hq : ∀ s, 0 ≤ q s) (hf : ∀ s, 0 ≤ f s)
    (hL : 0 ≤ L) (cap : ∀ s, c s ≤ L * q s)
    (test : ∀ s ∈ E, b ≤ f s) :
    (∑ s ∈ E, c s) * b ≤ L * ∑ s, q s * f s := by
  rw [sum_mul]
  calc
    _ ≤ ∑ s ∈ E, (L * q s) * f s := by
      refine sum_le_sum fun s hs => ?_
      exact (mul_le_mul_of_nonneg_left (test s hs) (hc s)).trans
        (mul_le_mul_of_nonneg_right (cap s) (hf s))
    _ ≤ ∑ s, (L * q s) * f s :=
      sum_le_sum_of_subset_of_nonneg (subset_univ E)
        fun s _ _ => mul_nonneg (mul_nonneg hL (hq s)) (hf s)
    _ = L * ∑ s, q s * f s := by simp only [mul_assoc, mul_sum]

#print axioms productBound
#print axioms tailBound
end ValueConversion
