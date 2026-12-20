import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace DirectTransfer

/-- Combine local head bounds with an orthogonal global noise charge.
The errors e are restricted projections of one root difference. -/
theorem direct {ι : Type*} (s : Finset ι) (m h e l : ι → ℝ) (a b : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (signal : ∑ i ∈ s, (h i)^2 ≤ b^2)
    (noise : ∑ i ∈ s, (e i)^2 ≤ a^2)
    (cut : ∀ i ∈ s, m i ≤ (h i+e i)^2+l i) :
    ∑ i ∈ s, m i ≤ (a+b)^2+∑ i ∈ s, l i := by
  have cs := sum_mul_sq_le_sq_mul_sq s h e
  have bound : (∑ i ∈ s, h i*e i)^2 ≤ (a*b)^2 := by
    rw [mul_pow, mul_comm (a^2)]
    exact cs.trans (mul_le_mul signal noise
      (sum_nonneg (fun i _ => sq_nonneg (e i))) (sq_nonneg b))
  have cross : ∑ i ∈ s, h i*e i ≤ a*b := by nlinarith [mul_nonneg ha hb]
  have t : ∑ i ∈ s, m i ≤
      ∑ i ∈ s, ((h i)^2+(e i)^2+2*(h i*e i)+l i) := by
    exact sum_le_sum fun i hi => by linarith [cut i hi]
  rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, ← mul_sum] at t
  linarith

#print axioms direct
end DirectTransfer
