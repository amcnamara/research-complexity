import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace MedianFeedbackReview

/-- Wrong inclusions add one positive measure, including at the total. -/
theorem positiveLeak (t q f : ℝ) (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hq : 0 ≤ q) (hf : q ≤ f) :
    -f ≤ q-t*f ∧ q-t*f ≤ f := by
  have hp := hq.trans hf
  constructor <;> nlinarith

/-- Scale by the true stopping mass, with p = 1. -/
theorem ratio (t y z leak eta delt : ℝ)
    (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hz : 999/1000 ≤ z)
    (ident : y-t*z = leak + eta - t*delt)
    (hl : -1/1000 ≤ leak ∧ leak ≤ 1/1000)
    (he : -1/1000 ≤ eta ∧ eta ≤ 1/1000)
    (hd : -1/1000 ≤ delt ∧ delt ≤ 1/1000) :
    -(3/999)*z ≤ y-t*z ∧ y-t*z ≤ 3/999*z := by
  have h1 := mul_le_mul_of_nonneg_left hd.2 ht
  have h2 := mul_le_mul_of_nonneg_left hd.1 ht
  constructor <;> linarith

/-- Decision-event inequalities expressed as an odds ratio. -/
theorem separated (p q : ℝ) (hp : 2/3 ≤ p) (hq : q ≤ 1/3)
    (hn : 0 ≤ q) : 4*q*(1-p) ≤ p*(1-q) := by
  nlinarith

/-- Rademacher partial-sum maximum via a stopped square. -/
theorem maximal (a j t : ℝ) (h : t^2*a ≤ j) (ht : 0 < t) :
    a ≤ j / t^2 := by
  apply (le_div_iff₀ (by positivity : 0 < t^2)).mpr
  rw [mul_comm]
  exact h

#print axioms positiveLeak
#print axioms ratio
#print axioms separated
#print axioms maximal
end MedianFeedbackReview
