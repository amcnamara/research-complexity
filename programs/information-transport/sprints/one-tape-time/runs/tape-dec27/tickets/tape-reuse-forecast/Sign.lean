import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GridForecast
open Finset

/-- Orthogonal columns and bounded squared norms suffice even with local
    signs and rectangle restrictions inside the two weight functions. -/
theorem rectangle {X Y : Type} [DecidableEq Y]
    (R : Finset X) (S : Finset Y) (H : X → Y → ℝ) (a : X → ℝ) (b : Y → ℝ)
    (N : ℝ) (pos : 0 ≤ N)
    (ortho : ∀ y ∈ S, ∀ z ∈ S, (∑ x ∈ R, H x y * H x z) = if y = z then N else 0)
    (row : (∑ x ∈ R, (a x)^2) ≤ N) (col : (∑ y ∈ S, (b y)^2) ≤ N) :
    (∑ x ∈ R, a x * ∑ y ∈ S, H x y * b y)^2 ≤ N^3 := by
  let u (x : X) := ∑ y ∈ S, H x y * b y
  have energy : (∑ x ∈ R, (u x)^2) = N * ∑ y ∈ S, (b y)^2 := by
    calc
      _ = ∑ x ∈ R, ∑ y ∈ S, ∑ z ∈ S, (H x y * H x z) * (b y * b z) := by
        apply sum_congr rfl
        intro x _
        unfold u
        rw [sq, sum_mul_sum]
        apply sum_congr rfl
        intro y _
        apply sum_congr rfl
        intro z _
        ring
      _ = ∑ y ∈ S, ∑ z ∈ S, (∑ x ∈ R, H x y * H x z) * (b y * b z) := by
        rw [sum_comm (s := R)]
        apply sum_congr rfl
        intro y _
        rw [sum_comm]
        exact sum_congr rfl fun _ _ => (sum_mul ..).symm
      _ = _ := by
        rw [mul_sum]
        apply sum_congr rfl
        intro y hy
        calc
          _ = ∑ z ∈ S, if y = z then N * (b y * b z) else 0 := by
            apply sum_congr rfl
            intro z hz
            rw [ortho y hy z hz, ite_mul, zero_mul]
          _ = _ := by rw [sum_ite_eq, if_pos hy, sq]
  refine (sum_mul_sq_le_sq_mul_sq R a u).trans ?_
  have nn : 0 ≤ ∑ x ∈ R, (u x)^2 := sum_nonneg fun _ _ => sq_nonneg _
  calc
    _ ≤ N * ∑ x ∈ R, (u x)^2 := mul_le_mul_of_nonneg_right row nn
    _ ≤ N * (N * N) := by
      rw [energy]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left col pos) pos
    _ = N^3 := by ring

#print axioms rectangle
end GridForecast
