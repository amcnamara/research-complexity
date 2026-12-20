import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace NoSide

/-- Conditional on an auxiliary cell, coarsening loses at most the
smaller of the two incompatible probabilities. -/
theorem coarsen {x z : ℝ} (hx : 0 ≤ x) (hz : 0 ≤ z) :
    (min x z)^2 ≤ x*z := by
  rcases le_total x z with h|h
  · rw [min_eq_left h, pow_two]
    exact mul_le_mul_of_nonneg_left h hx
  · rw [min_eq_right h, pow_two]
    exact mul_le_mul_of_nonneg_right h hz

theorem tangent (s x : ℝ) {k : ℝ} (hk : 0 < k) :
    s*x-2*k*x^2 ≤ s^2/(8*k) := by
  apply (le_div_iff₀ (by linarith : 0 < 8*k)).mpr
  nlinarith [sq_nonneg (s-4*k*x)]

theorem cascade (p : ℝ) :
    (19/40 : ℝ)*(1-1/10) + (1-19/40)*(1/10) = 12/25 ∧
    p/2+(1-p)/2 = 1/2 := by
  constructor <;> ring

theorem saving {a b r s : ℝ}
    (hi : 454/1000 < r) (ar : a ≤ r) (bs : b ≤ s)
    (split : a ≤ 403/1000 ∨ b ≤ s-33/100) :
    a+b ≤ r+s-51/1000 := by
  rcases split with h|h <;> linarith

#print axioms coarsen
#print axioms tangent
#print axioms cascade
#print axioms saving
end NoSide
