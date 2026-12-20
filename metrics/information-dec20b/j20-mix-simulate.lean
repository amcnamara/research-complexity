import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Simulate
open Finset

/-- Attempts may use different proposals. Accepted sublaws have a common
    shape, hence even nonuniform reach probabilities do not change it. -/
theorem accept {ι : Type*} (s : Finset ι) (reach a mass : ι → ℝ) (p : ℝ)
    (hyp : ∀ i ∈ s, mass i = a i * p) :
    (∑ i ∈ s, reach i * mass i) = (∑ i ∈ s, reach i * a i) * p := by
  rw [sum_mul]
  apply sum_congr rfl
  intro i hi
  rw [hyp i hi, mul_assoc]

/-- Truncation and per-attempt errors charge additively. -/
theorem trialCost {ι : Type*} (s : Finset ι) (loss : ι → ℝ) (tail δ e : ℝ)
    (per : ∀ i ∈ s, loss i ≤ e) (cost : (s.card : ℝ)*e ≤ δ/2)
    (timeout : tail ≤ δ/2) : tail + ∑ i ∈ s, loss i ≤ δ := by
  have h := sum_le_sum per
  rw [sum_const, nsmul_eq_mul] at h
  linarith

/-- Exact completion of the two reserved products from the linear equation.
    The identity covers both odd and even group sums. -/
theorem complete (a b u v q y z c d : ℤ)
    (h : a*u+b*v = y) (hz : z = q^2*(c*(a+b)+d*y)) :
    (q*a)*(q*(c+d*u)) + (q*b)*(q*(c+d*v)) = z := by
  rw [hz, ← h]
  ring

#print axioms accept
#print axioms trialCost
#print axioms complete
end Simulate
