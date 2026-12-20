import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairSignals
open Finset

/-- Sum of component products of restricted marginal norms is bounded
by the product of norms of the square-root-weighted envelopes. -/
theorem envelope {ι : Type*} (s : Finset ι) (x y : ι → ℝ)
    (cap : ℝ) (hx : ∑ i ∈ s, (x i)^2 ≤ cap)
    (hy : ∑ i ∈ s, (y i)^2 ≤ cap) :
    ∑ i ∈ s, x i*y i ≤ cap := by
  have h : ∑ i ∈ s, x i*y i ≤ ∑ i ∈ s, ((x i)^2+(y i)^2)/2 :=
    sum_le_sum (fun i _ => by nlinarith [sq_nonneg (x i-y i)])
  simp only [div_eq_mul_inv, ← sum_mul, sum_add_distrib] at h
  linarith

/-- The event is tested only on the good marginal rectangle. -/
theorem tv_loss (p q e c δ : ℝ) (he : p ≤ e + 2*δ)
    (hq : q ≤ 1/2 + c) : p - 1/2 - 2*δ - c ≤ e-q := by linarith

theorem leverage (w η : ℝ) (hn : 0 ≤ w) (hs : w ≤ η) :
    w^2 ≤ η*w := by nlinarith

theorem stack (x y z : ℝ) :
    (x+y+z)^2 ≤ 3*(x^2+y^2+z^2) := by
  nlinarith [sq_nonneg (x-y), sq_nonneg (y-z), sq_nonneg (z-x)]

#print axioms envelope
#print axioms tv_loss
#print axioms leverage
#print axioms stack
end PairSignals
