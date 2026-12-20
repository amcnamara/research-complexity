import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace CheckTotal
open Finset

/-- Local directional information D is measured after multiplication by n.
At each turn k is the external block information, l is the leakage summed
over coordinates of the nonspeaker. The gap G is in bits for the whole word. -/
theorem localCharge (m : ℕ) (D G k l : ℕ → ℝ)
    (d d0 y o j z C B E : ℝ)
    (initial : D 0 ≤ d0 + y + j - 2 * G 0)
    (turn : ∀ t < m, D (t+1) - D t ≤ k t + l t + G t - G (t+1))
    (other : (∑ t ∈ range m, l t) + E ≤ G 0 + d - d0)
    (external : j + (∑ t ∈ range m, k t) + z ≤ B)
    (deficit : y + o ≤ d)
    (output : C ≤ o + z) :
    D m + C + G m + E ≤ B + 2*d := by
  have h := sum_le_sum (s := range m) fun i hi => turn i (mem_range.mp hi)
  rw [sum_range_sub, sum_sub_distrib, sum_add_distrib, sum_add_distrib] at h
  have g := sum_range_sub G m
  rw [sum_sub_distrib] at g
  linarith

#print axioms localCharge
end CheckTotal
