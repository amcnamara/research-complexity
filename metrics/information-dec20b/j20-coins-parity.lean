import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NoisyParity
open Finset

/-- Exponent left after paying for all h edge-density deficits. -/
theorem amplify (q h : ℝ) (hh : q*h = 1024) :
    q*h/128 - (q/512)*h = 6 := by linarith

/-- The union of a passing tuple of edges passes the same relative bound. -/
theorem pool {ι : Type*} (s : Finset ι) (counts errors : ι → ℝ) (k : ℝ)
    (size : ∀ i ∈ s, k/8 ≤ counts i)
    (err : ∀ i ∈ s, 64 * errors i ≤ counts i) :
    (s.card : ℝ) * k / 8 ≤ ∑ i ∈ s, counts i ∧
      64 * (∑ i ∈ s, errors i) ≤ ∑ i ∈ s, counts i := by
  constructor
  · have H : ∑ _i ∈ s, k/8 ≤ ∑ i ∈ s, counts i := sum_le_sum size
    rw [sum_const, nsmul_eq_mul] at H
    linarith
  · rw [mul_sum]
    exact sum_le_sum err

/-- Reduction from pointwise estimates on n candidate indices to a TV lower bound. -/
theorem variation {ι : Type*} (s : Finset ι) (bad : ι → ℝ)
    (u t tv e δ γ : ℝ)
    (upper : u ≤ 1/2 + 2*e + δ + ∑ i ∈ s, bad i)
    (lower : 3/4 - δ ≤ t) (test : t-u ≤ tv)
    (small : ∀ i ∈ s, bad i ≤ γ) :
    1/4 - 2*e - 2*δ - (s.card : ℝ)*γ ≤ tv := by
  have H : ∑ i ∈ s, bad i ≤ ∑ _i ∈ s, γ := sum_le_sum small
  rw [sum_const, nsmul_eq_mul] at H
  linarith

#print axioms amplify
#print axioms pool
#print axioms variation
end NoisyParity
