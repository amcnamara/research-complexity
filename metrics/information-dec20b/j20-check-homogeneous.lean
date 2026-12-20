import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HomogeneousCheck
open Finset

/-- Conditional probability roots on the event. The competitor can
freely rescale the event. A small conditional affinity still costs. -/
theorem residual {I : Type*} (s : Finset I) (x y : I → ℝ) (r t a e : ℝ)
    (hx : ∑ i ∈ s, x i ^ 2 = 1)
    (hy : ∑ i ∈ s, y i ^ 2 = 1)
    (ha : ∑ i ∈ s, x i * y i = a)
    (gap : a ^ 2 ≤ 1 - e) :
    r ^ 2 * e ≤ ∑ i ∈ s, (r * x i - t * y i) ^ 2 := by
  have id : ∑ i ∈ s, (r * x i - t * y i) ^ 2 =
      r^2 * (∑ i ∈ s, x i ^ 2) + t^2 * (∑ i ∈ s, y i ^ 2)
      - (2*r*t) * (∑ i ∈ s, x i * y i) := by
    rw [mul_sum, mul_sum, mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    ring
  rw [id, hx, hy, ha]
  nlinarith only [sq_nonneg (t-r*a), mul_le_mul_of_nonneg_left gap (sq_nonneg r)]

/-- A finite step of the backward recursion with arbitrary dependence
of the next-window affinity on the history. -/
theorem step {I : Type*} (s : Finset I) (w v : I → ℝ) (b : ℝ) (n : ℕ)
    (hw : ∀ i, 0 ≤ w i) (hb : 0 ≤ b) (hs : ∑ i ∈ s, w i ≤ b)
    (h : ∀ i, v i ≤ b ^ n) :
    ∑ i ∈ s, w i * v i ≤ b ^ (n + 1) := by
  rw [pow_succ']
  apply le_trans _ (mul_le_mul_of_nonneg_right hs (pow_nonneg hb n))
  rw [sum_mul]
  exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (hw i)

/-- Explicit dyadic scaling budget at dimension 216. -/
theorem traceBudget :
    (2*216:ℝ) * (8*216 + 144/4 + 3/2) ≤ 1024^2 := by norm_num

#print axioms residual
#print axioms step
#print axioms traceBudget
end HomogeneousCheck
