import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CoherentCheck
open Finset

/-- Slicing a joint tensor, applying a dual tester, and taking the
trace on the quotient reproduces the original joint pairing.
q is a quotient coordinate, z is a Hermitian tester coordinate. -/
theorem traceIdentity {α β γ : Type} (q : Finset α) (z : Finset β) (t : Finset γ)
    (v : γ → α → ℝ) (b : γ → β → ℝ) (j : β → α → ℝ) :
    (∑ a ∈ q, ∑ i ∈ z, (∑ l ∈ t, v l a * b l i) * j i a) =
       ∑ l ∈ t, ∑ i ∈ z, b l i * (∑ a ∈ q, j i a * v l a) := by
  simp only [sum_mul, mul_sum]
  rw [sum_comm]
  calc
    _ = ∑ i ∈ z, ∑ l ∈ t, ∑ a ∈ q, b l i * (j i a * v l a) := by
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      refine sum_congr rfl fun l _ => sum_congr rfl fun a _ => ?_
      ring
    _ = _ := sum_comm

/-- Absolute trace via independent dual coordinate bounds. -/
theorem traceBound {α : Type} (q : Finset α) (a : α → ℝ) (c : ℝ)
    (h : ∀ i ∈ q, |a i| ≤ c) :
    |∑ i ∈ q, a i| ≤ q.card * c := by
  apply le_trans (abs_sum_le_sum_abs a q)
  simpa using (sum_le_sum h)

/-- The normalized swap pairing and candidate residual have identical cost. -/
theorem swap (d : ℝ) (hd : d ≠ 0) :
    d^2 - 1 = (d^2-d)*(1+1/d) := by
  have h : d * (1/d) = 1 := by rw [mul_one_div, div_self hd]
  calc
    _ = d^2-d + (d-1)*(d*(1/d)) := by rw [h]; ring
    _ = _ := by ring

#print axioms traceIdentity
#print axioms traceBound
#print axioms swap
end CoherentCheck
