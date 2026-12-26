import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ClipDual

theorem bitMean (t a b : ℝ) :
    ((1+t)/2*a + (1-t)/2*b) - ((1-t)/2*a + (1+t)/2*b) = t*(a-b) := by
  ring

theorem commute (t u : ℝ) :
    (1+t)/2*((1+u)/2) + (1-t)/2*((1-u)/2) = (1+t*u)/2 ∧
    (1+t)/2*((1-u)/2) + (1-t)/2*((1+u)/2) = (1-t*u)/2 := by
  constructor <;> ring

theorem tangent (a x : ℝ) :
    min 1 (2*a*x-a^2) ≤ min 1 (x^2) := by
  exact min_le_min_left _ (by nlinarith [sq_nonneg (x-a)])

theorem attain (x : ℝ) :
    ∃ a : ℝ, -1 ≤ a ∧ a ≤ 1 ∧ min 1 (2*a*x-a^2) = min 1 (x^2) := by
  by_cases h : x < -1
  · refine ⟨-1, le_rfl, by norm_num, ?_⟩
    have h₁ : 1 ≤ 2*(-1)*x-(-1)^2 := by linarith
    rw [min_eq_left h₁, min_eq_left (by nlinarith : 1 ≤ x^2)]
  by_cases k : x ≤ 1
  · refine ⟨x, le_of_not_gt h, k, ?_⟩
    rw [show 2*x*x-x^2 = x^2 by ring]
  · refine ⟨1, by norm_num, le_rfl, ?_⟩
    have h₁ : 1 ≤ 2*1*x-1^2 := by linarith
    rw [min_eq_left h₁, min_eq_left (by nlinarith : 1 ≤ x^2)]

theorem mixture (p a x : ℝ) (hp : 0 ≤ p) (hq : p ≤ 1) :
    min 1 (2*a*x-a^2) ≤ 1 - p*(1+a^2) + 2*p*a*x := by
  rcases le_total 1 (2*a*x-a^2) with h | h
  · rw [min_eq_left h]
    linarith [mul_le_mul_of_nonneg_left h hp]
  · rw [min_eq_right h]
    linarith [mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hq)]

theorem centre (z x : ℝ) : -(x^2) ≤ z^2-2*z*x := by
  nlinarith [sq_nonneg (z-x)]

#print axioms bitMean
#print axioms commute
#print axioms tangent
#print axioms attain
#print axioms mixture
#print axioms centre
end ClipDual
