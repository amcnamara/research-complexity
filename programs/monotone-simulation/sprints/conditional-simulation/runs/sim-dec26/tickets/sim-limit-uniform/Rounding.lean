import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IntegralCounts
open Finset

/-- Preserve the inner product against the error from all preceding moves. -/
theorem orthogonal (s : Finset ℕ) (e v : ℕ → ℝ)
    (cross : ∑ i ∈ s, e i * v i = 0) :
    ∑ i ∈ s, (e i + v i)^2 = (∑ i ∈ s, (e i)^2) + ∑ i ∈ s, (v i)^2 := by
  have h : ∑ i ∈ s, (e i + v i)^2 =
      ∑ i ∈ s, ((e i)^2 + (v i)^2 + 2*(e i*v i)) := by
    refine sum_congr rfl fun i _ => ?_
    ring
  rw [h, sum_add_distrib, sum_add_distrib, ← mul_sum, cross, mul_zero, add_zero]

/-- The number of coordinates left in the open unit box after adding
two scalar constraints to the two k-dimensional spaces. -/
theorem halve (n k a : ℕ) (hn : 16 ≤ n) (hk : 8*k ≤ n)
    (ha : a ≤ 2*k + 2) : 2*a ≤ n := by
  omega

/-- Squared cost of one partial rounding using the residual spectral bound. -/
theorem charge (B n q r d : ℝ) (hq : 0 ≤ q)
    (spectral : q*n ≤ 512*B) (move : d ≤ n)
    (cost : r ≤ q*d) : r ≤ 512*B := by
  exact cost.trans ((mul_le_mul_of_nonneg_left move hq).trans spectral)

/-- Choose the direction of a two-coordinate swap to decrease the
sum of squared error and residual Bernoulli variance. -/
theorem swap (x y e t c w : ℝ) (hd : t*(c+y-x) ≤ 0) (hw : w ≤ 2) :
    e + 2*t*c + t^2*w + (x+t)*(1-(x+t)) + (y-t)*(1-(y-t))
    ≤ e + x*(1-x) + y*(1-y) := by
  nlinarith only [hd, mul_le_mul_of_nonneg_left hw (sq_nonneg t)]

/-- Both feasible directions exist for a fractional pair. -/
theorem choose (x y c : ℝ) (hx : 0 < x ∧ x < 1) (hy : 0 < y ∧ y < 1) :
    ∃ t : ℝ, t*(c+y-x) ≤ 0 ∧ 0 ≤ x+t ∧ x+t ≤ 1 ∧ 0 ≤ y-t ∧ y-t ≤ 1 ∧
      (x+t = 0 ∨ x+t = 1 ∨ y-t = 0 ∨ y-t = 1) := by
  rcases le_total (c+y-x) 0 with h|h
  · refine ⟨min (1-x) y, mul_nonpos_of_nonneg_of_nonpos (le_min (by linarith) hy.1.le) h, ?_⟩
    rcases le_total (1-x) y with g|g
    · rw [min_eq_left g]; refine ⟨?_, ?_, ?_, ?_, Or.inr (Or.inl ?_)⟩ <;> linarith
    · rw [min_eq_right g]; refine ⟨?_, ?_, ?_, ?_, Or.inr (Or.inr (Or.inl ?_))⟩ <;> linarith
  · refine ⟨max (-x) (y-1), mul_nonpos_of_nonpos_of_nonneg
      (max_le (by linarith) (by linarith)) h, ?_⟩
    rcases le_total (y-1) (-x) with g|g
    · rw [max_eq_left g]; refine ⟨?_, ?_, ?_, ?_, Or.inl ?_⟩ <;> linarith
    · rw [max_eq_right g]; refine ⟨?_, ?_, ?_, ?_, Or.inr (Or.inr (Or.inr ?_))⟩ <;> linarith

#print axioms orthogonal
#print axioms halve
#print axioms charge
#print axioms swap
#print axioms choose
end IntegralCounts
