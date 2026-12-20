import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ConditionalJunta
open Finset

/-- Fourth moment expansion. h is the centered scaled noise,
m₂ and m₄ are its two even moments. -/
theorem mixed (a h : ℝ) : 4*a*h^3 ≤ 2*a^2*h^2 + 2*h^4 := by
  nlinarith [sq_nonneg (a*h-h^2)]

theorem fourth (a v m₂ m₃ m₄ : ℝ)
    (cross : 4*a*m₃ ≤ 2*a^2*m₂ + 2*m₄)
    (variance : 4*m₂ ≤ v) (fourthBound : 3*m₄ ≤ v^2) :
    a^4 + 6*a^2*m₂ + 4*a*m₃ + m₄ ≤ (a^2+v)^2 := by
  nlinarith [mul_le_mul_of_nonneg_left variance (sq_nonneg a)]

/-- A sum of small low-degree gradient terms and an additive
squared error from the taper. -/
theorem residual {ι : Type*} (S : Finset ι) (w a e : ι → ℝ) (coef A E : ℝ)
    (nonneg : 0 ≤ coef) (site : ∀ i ∈ S, w i ≤ 2*coef*a i + 2*e i)
    (budget : ∑ i ∈ S, a i ≤ A) (loss : ∑ i ∈ S, e i ≤ E) :
    ∑ i ∈ S, w i ≤ 2*coef*A + 2*E := by
  refine (sum_le_sum site).trans ?_
  rw [sum_add_distrib, ← mul_sum, ← mul_sum]
  exact add_le_add (mul_le_mul_of_nonneg_left budget (by linarith))
    (mul_le_mul_of_nonneg_left loss (by norm_num))

#print axioms mixed
#print axioms fourth
#print axioms residual
end ConditionalJunta
