import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace SliceTransfer
open Finset

noncomputable def rate (M j : ℝ) := j*(M+1-j)/M

-- The small root is the required harmonic index.
theorem smallRoot (M j t : ℝ) (hp : 0 < M) (hj : j ≤ M/4)
    (ht : t ≤ M/2) (eq : (M+1)*t = M*rate M j + t^2) : t = j := by
  have h : M*rate M j = j*(M+1-j) := by
    unfold rate
    field_simp
  rw [h] at eq
  have e : (t-j)*(M+1-t-j) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (by linarith))

theorem stepGap (M j : ℝ) (hp : 0 < M) (hj : j ≤ M/4) :
    1/2 ≤ rate M j - rate M (j-1) := by
  unfold rate
  rw [← sub_div, le_div_iff₀ hp]
  linarith

-- Apply this to a scalar dual evaluation of the vector polynomial.
-- a are weighted transposition moments, with alternating signs removed.
theorem recover {I : Type*} (s : Finset I) (p : ℕ) (v x : I → ℝ)
    (a b : ℕ → ℝ) (cap u : ℝ)
    (mom : ∀ m ∈ range (p+1), a m = ∑ j ∈ s, v j * x j ^ m)
    (maj : ∀ m ∈ range (p+1), |b m| ≤ cap * u^m) :
    |∑ j ∈ s, v j * (∑ m ∈ range (p+1), b m * x j ^ m)| ≤
      cap * ∑ m ∈ range (p+1), |a m| * u^m := by
  have swap : (∑ j ∈ s, v j * (∑ m ∈ range (p+1), b m * x j ^ m)) =
      ∑ m ∈ range (p+1), b m * a m := by
    simp_rw [mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro m hm
    rw [mom m hm, mul_sum]
    exact sum_congr rfl fun _ _ => by ring
  rw [swap, mul_sum]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro m hm
  rw [abs_mul]
  exact (mul_le_mul_of_nonneg_right (maj m hm) (abs_nonneg (a m))).trans_eq (by ring)

-- Signed interpolation of coefficients at nonpositive arguments.
theorem coefficients {J : Type*} (nodes : Finset J) (v : J → ℝ)
    (weights : J → ℕ → ℝ) (d : ℕ) (t : ℝ) (ht : 0 ≤ t)
    (unit : ∀ j ∈ nodes, |v j| ≤ 1) :
    (∑ m ∈ range (d+1), |∑ j ∈ nodes, v j * weights j m| * t^m)
    ≤ ∑ j ∈ nodes, ∑ m ∈ range (d+1), |weights j m| * t^m := by
  rw [sum_comm (s := nodes)]
  refine sum_le_sum ?_
  intro m _
  rw [← sum_mul]
  refine mul_le_mul_of_nonneg_right ?_ (pow_nonneg ht m)
  apply (abs_sum_le_sum_abs _ _).trans
  exact sum_le_sum fun j hj => by
    rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) (unit j hj)

#print axioms smallRoot
#print axioms stepGap
#print axioms recover
#print axioms coefficients
end SliceTransfer
