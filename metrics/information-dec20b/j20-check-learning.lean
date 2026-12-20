import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountCheck

/-- p and q are masses of an exposed cell and x and y are point
probabilities conditional on that cell. No division by rare masses. -/
theorem cell (p q x y : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    min (p*x) (q*y) ≤ (p+q)*min x y := by
  rcases le_total x y with h|h
  · rw [min_eq_left h, add_mul]
    exact (min_le_left _ _).trans (le_add_of_nonneg_right (mul_nonneg hq hx))
  · rw [min_eq_right h, add_mul]
    exact (min_le_right _ _).trans (le_add_of_nonneg_left (mul_nonneg hp hy))

/-- Difference of same and different pair zero probabilities multiplied by
n(n-1), for k full blocks and s the conditional zero chance at a nonfull block. -/
theorem gap (n k q s : ℝ) (hs : 2*s*(1-q)=1) :
    (n-k)*(n-1)*(s/2) - (n-k)*(n-k-1)*s^2 =
      s^2*(n-k)*(k-(n-1)*q) := by
  have he : s/2 = s^2*(1-q) := by nlinarith [congrArg (fun a => s*a) hs]
  rw [he]
  ring

/-- Centering exposes the limit after dividing by n-1. -/
theorem center (n q j : ℝ) :
    (n-(n*q+j))*((n*q+j)-(n-1)*q) =
    n*(1-q)*q + (n*(1-q)-q)*j - j^2 := by ring

#print axioms cell
#print axioms gap
#print axioms center
end CountCheck
