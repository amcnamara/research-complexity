import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OneScalar

/-- Upon reinserting the word, each compatible full word incurs the
    multiplicity of its accepted occurrences, regardless of the proposal. -/
theorem countCharge {X J : Type*} [Fintype X] [Fintype J] (F : X → ℝ)
    (I : J → X → ℝ) (c : ℝ) (h : ∀ x, 0 ≤ F x)
    (hc : ∀ x, ∑ j, I j x ≤ c) :
    ∑ j, ∑ x, I j x * F x ≤ c * ∑ x, F x := by
  rw [Finset.sum_comm, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro x _
  rw [← Finset.sum_mul]
  exact mul_le_mul_of_nonneg_right (hc x) (h x)

/-- The two tangent directions cancel the odd terms in the quadratic
    Taylor model. The letters stand for the contractions of the three
    matrix coefficients with the two probe vectors. -/
theorem evenMean (s t a b c d e f g h k : ℝ) :
    ((s^2*a-2*s*b+c + t*(s^2*d-2*s*e+f) + t^2*(s^2*g-2*s*h+k)) +
     (s^2*a+2*s*b+c - t*(s^2*d+2*s*e+f) + t^2*(s^2*g+2*s*h+k)))/2 =
    s^2*a+c-2*t*s*e + t^2*(s^2*g+k) := by
  ring

/-- Given the two conditional Hölder factors after controlling the
    leverage, the large-moment case only pays twice the root residual.
    Here a is the 2p norm and b its (2p-1) power. -/
theorem powerStep (a b x r z : ℝ) (hb : 0 < b) (hr : 0 ≤ r)
    (hz : z ≤ 2*b) (h : b*a ≤ b*x + z*r) : a ≤ x + 2*r := by
  apply le_of_mul_le_mul_left _ hb
  linarith only [h, mul_le_mul_of_nonneg_right hz hr]

/-- Rank M second moment loss even after optimizing scale. After
    clearing denominators use d*(M+2) - M*(d+2) = 2*(d-M). -/
theorem rankLoss (d m s : ℝ) (hd : 0 ≤ d)
    (h : 1 ≤ s) (hm : 0 ≤ m) :
    2*(d-m) ≤ d*(m+2)*s-m*(d+2) := by
  have h0 : 0 ≤ d*(m+2) := mul_nonneg hd (by linarith)
  linarith only [mul_le_mul_of_nonneg_left h h0]

#print axioms countCharge
#print axioms evenMean
#print axioms powerStep
#print axioms rankLoss
end OneScalar
