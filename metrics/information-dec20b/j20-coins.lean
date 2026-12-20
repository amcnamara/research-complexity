import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenPilot
open Finset

/-- Conditional twin product on a finite fiber, for either copy experiment. -/
theorem twin {ι : Type*} (s : Finset ι) (p w : ι → ℝ) (c : ℝ)
    (hp : ∑ i ∈ s, p i = 1) :
    ((∑ i ∈ s, p i * w i) - c)^2 =
      ∑ i ∈ s, ∑ j ∈ s, p i * p j * ((w i - c) * (w j - c)) := by
  have h : (∑ i ∈ s, p i * w i) - c = ∑ i ∈ s, p i * (w i - c) := by
    simp only [mul_sub, sum_sub_distrib, ← sum_mul, hp, one_mul]
  rw [h, pow_two, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  ring

/-- Conditional covariance of two independent pilot masks after regressing on R. -/
theorem covariance (p v : ℝ) :
    p^2*v - p*(p*v) - p*(p*v) + p^2*v = 0 ∧
    p*v - p*(p*v) - p*(p*v) + p^2*v = p*(1-p)*v :=
  ⟨by ring, by ring⟩

/-- Scalar Gaussian exponent, cleared of denominators, p = δ^k. -/
theorem split (d r p : ℝ) :
    (1-p)*d^2 + p*(r-d)^2 = (d-p*r)^2 + p*(1-p)*r^2 := by ring

/-- Squared norm improvement for a candidate direction q of norm at most one.
a is its inner product with the previous residual. -/
theorem greedy (r a q : ℝ) (hq : q ≤ 1) :
    r - 2*a*a + a^2*q ≤ r - a^2 := by
  nlinarith [mul_le_mul_of_nonneg_left hq (sq_nonneg a)]

#print axioms twin
#print axioms covariance
#print axioms split
#print axioms greedy
end HiddenPilot
