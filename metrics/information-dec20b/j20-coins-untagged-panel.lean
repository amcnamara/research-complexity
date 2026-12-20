import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UntaggedPanel
open Finset

/-- When the unconditioned second moment has no slack, no conditional
mean can be left to correlate with a recorded parity. -/
theorem no_slack (second variance base error mean2 corr : ℝ)
    (decomp : second = variance + mean2)
    (upper : second ≤ base + error) (lower : base - error ≤ variance)
    (parity : corr^2 ≤ mean2) : corr^2 ≤ 2*error := by
  linarith

/-- The lift is centered given each displayed sign. The two assignments
of the input have probabilities (1±ρw)/2 given the displayed w. -/
theorem lift (w ρ p m b : ℝ) (sq : w^2 = 1)
    (offset : ρ*b = -(1-ρ^2)*(p+m)) :
    (1+ρ*w)*(2*p*(w-ρ)+b) + (1-ρ*w)*(2*m*(w+ρ)-b) = 0 := by
  linear_combination 2*w*offset + (2*p*ρ-2*m*ρ)*sq

/-- A low-dimensional marginal list need only approximate the same
flags except on an active set of vanishing relative size. -/
theorem mismatch {I : Type*} (s : Finset I) (f : I → ℝ) :
    (∑ i ∈ s, |f i|)^2 ≤ s.card * ∑ i ∈ s, (f i)^2 := by
  have h : 2*(∑ i ∈ s, |f i|)^2 ≤
      ∑ i ∈ s, ∑ j ∈ s, ((f i)^2+(f j)^2) := by
    rw [sq, sum_mul, mul_sum]
    apply sum_le_sum
    intro i _
    rw [mul_sum, mul_sum]
    apply sum_le_sum
    intro j _
    nlinarith [sq_nonneg (|f i|-|f j|), sq_abs (f i), sq_abs (f j)]
  simp only [sum_add_distrib, sum_const, nsmul_eq_mul, ← mul_sum] at h
  linarith

theorem split (a u M : ℝ) (hu : M ≤ |u|) :
    2*M*|a*u| ≤ a^2 + u^4 := by
  rw [abs_mul]
  have h := mul_le_mul_of_nonneg_right hu (mul_nonneg (abs_nonneg a) (abs_nonneg u))
  have h' : |a|^2 = a^2 := sq_abs a
  have h'' : |u|^2 = u^2 := sq_abs u
  have h₁ : 2*M*(|a| *|u|) ≤ 2*|a| *u^2 := by
    rw [← h'']
    linarith
  nlinarith [sq_nonneg (|a|-u^2)]

/-- Recover squared root mass by keeping exactly one active site.
The zero mass case needs no division. -/
theorem active {I : Type*} (s : Finset I) (p f : I → ℝ) (l q : ℝ)
    (hl : 0 ≤ l) (hp : ∀ i ∈ s, 0 ≤ p i)
    (hf : ∀ i ∈ s, 0 ≤ f i) (hb : ∀ i ∈ s, f i ≤ l)
    (moment : ∑ i ∈ s, p i*(f i)^2 = q*l^2) :
    q*l ≤ ∑ i ∈ s, p i*f i := by
  rcases hl.eq_or_lt with h|h
  · rw [← h, mul_zero]
    exact sum_nonneg (fun i hi => mul_nonneg (hp i hi) (hf i hi))
  apply le_of_mul_le_mul_right _ h
  rw [mul_assoc, ← sq, ← moment, sum_mul]
  exact sum_le_sum (fun i hi => by
    rw [sq, mul_assoc]
    exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (hb i hi) (hf i hi)) (hp i hi))

#print axioms no_slack
#print axioms lift
#print axioms mismatch
#print axioms split
#print axioms active
end UntaggedPanel
