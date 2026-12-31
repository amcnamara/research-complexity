import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! The conditional moment cancellation and invariance at the fixed average. -/
namespace JointSpans
open Finset

theorem reading {I J : Type*} [Fintype I] [Fintype J] [DecidableEq J]
    (left right : I → J → ℝ) (c n : I → ℝ)
    (pick : ∀ j r, ∑ i, left i j * right i r * c i = if j = r then 1 else 0)
    (noise : ∀ j r, ∑ i, left i j * right i r * n i = 0)
    (word : J → ℝ) (j : J) (x H : ℝ) :
    ∑ i, left i j * ((∑ r, right i r * word r) * (c i*x + n i*H)) =
      word j * x := by
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm]
  have rearrange (i : I) (r : J) :
      left i j * (right i r * word r * (c i*x + n i*H)) =
        (left i j * right i r * c i) * (word r*x) +
        (left i j * right i r * n i) * (word r*H) := by ring
  simp_rw [rearrange, sum_add_distrib, ← sum_mul, pick, noise]
  simp [ite_mul]

theorem preserve {I : Type*} (S : Finset I) (base noise : I → ℝ)
    (H avg : ℝ) (h : ∑ i ∈ S, noise i = S.card * avg) :
    ∑ i ∈ S, (base i + H * (noise i - avg)) = ∑ i ∈ S, base i := by
  rw [sum_add_distrib, ← mul_sum, sum_sub_distrib, h]
  simp

#print axioms reading
#print axioms preserve
end JointSpans
