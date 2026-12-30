import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PaidCells
open Finset

/-- One paid cell, with a mismatch on the prescribed side and the
other side read at its one endpoint. -/
theorem mismatch (x q y t w : ℝ) (hq : q = 0 ∨ q = 1) :
    (w + t*(1 - 2*q)*y)*(q + (1 - 2*q)*x) =
    w*(q + (1 - 2*q)*x) + t*(x-q)*y := by
  rcases hq with h | h <;> rw [h] <;> ring

/-- A strict price interval preserves positive multipliers for every
mismatch, including when the opposing bit is zero. -/
theorem positive (w z : ℝ) (hw : 0 < w) (hz : |z| ≤ w/2) :
    0 < w + z := by
  have h := (abs_le.mp hz).1
  linarith

/-- Homogeneous cube slacks pay for one raw term of the perturbation
and one equal share of the guard weight. -/
theorem guard (w t x weight : ℝ) :
    (w+t)*x + w*(weight-x) = w*weight + t*x := by ring

/-- Splitting a cell into a lower and an upper slack keeps its payment. -/
theorem split (s weight t : ℝ) : weight*s + weight*(t-s) = weight*t := by ring

/-- A bound for two separate root mean squares from the squared
sum of the two nonnegative slacks. -/
theorem splitRms (a b : ℝ) (h : a^2+b^2 ≤ 1/4) :
    (a+b)^2 ≤ 1/2 := by
  nlinarith [sq_nonneg (a-b)]

/-- The trace argument counts only newly supplied large projections.
Here z indexes the remaining projected contributions including all old ones. -/
theorem newDirections {I : Type*} (s : Finset I) (z a : I → ℝ)
    (d r g c : ℝ) (hd : 0 ≤ d) (hc : 0 ≤ c)
    (id : (d-r)/4 = ∑ i ∈ s, z i)
    (each : ∀ i ∈ s, z i ≤ c*a i)
    (budget : ∑ i ∈ s, a i ≤ g*d) (cap : c*g ≤ 1/16) :
    3*d/4 ≤ r := by
  have h : (d-r)/4 ≤ d/16 := by
    calc
      _ = ∑ i ∈ s, z i := id
      _ ≤ ∑ i ∈ s, c*a i := sum_le_sum each
      _ = c * ∑ i ∈ s, a i := by rw [mul_sum]
      _ ≤ c*(g*d) := mul_le_mul_of_nonneg_left budget hc
      _ ≤ d/16 := by rw [← mul_assoc]; linarith [mul_le_mul_of_nonneg_right cap hd]
  linarith

/-- Average indicator of a slot surviving all tests, already weighted
by its total support frequency. No independence between slots. -/
theorem total {I : Type*} (s : Finset I) (charge : I → ℝ)
    (m v : ℝ) (each : ∀ i ∈ s, charge i ≤ v)
    (need : m ≤ ∑ i ∈ s, charge i) : m ≤ (s.card : ℝ)*v := by
  have h := need.trans (sum_le_sum each)
  rw [sum_const, nsmul_eq_mul] at h
  exact h

end PaidCells
