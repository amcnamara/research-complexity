import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace FailureMix
open Finset
noncomputable section

/-- Upper envelope of the projected Walsh terms in (10). -/
theorem dominates {I : Type} [Fintype I] (a v : I → ℝ)
    (ha : ∀ i, |a i| ≤ 1) :
    |∑ i, a i * v i| ≤ ∑ i, |v i| := by
  classical
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  rw [abs_mul]
  exact (mul_le_mul_of_nonneg_right (ha i) (abs_nonneg _)).trans (one_mul _).le

/-- Exact change of density in (11) for one law and one reading.
    The inputs include zero mass and the adjoint identity for the
    projected density. We allow arbitrary nonnegative reference mass. -/
theorem envelope {X : Type} [Fintype X] (μ d w q f low : X → ℝ)
    (hd : ∀ x, 0 ≤ d x) (hw : ∀ x, |q x| ≤ w x)
    (hbase : ∀ x, 0 ≤ μ x) (hmass : ∑ x, μ x * d x = 1)
    (hzero : ∑ x, μ x * q x = 0)
    (hadj : ∑ x, μ x * q x * f x = ∑ x, μ x * d x * (f x - low x)) :
    let c := 1 + ∑ x, μ x * w x
    let y := fun x => (d x - q x + w x) / c
    (∀ x, 0 ≤ y x) ∧ (∑ x, μ x * y x) = 1 ∧
      c * (∑ x, μ x * y x * f x) =
        (∑ x, μ x * d x * low x) + ∑ x, μ x * w x * f x := by
  intro c y
  have pos : 0 < c := add_pos_of_pos_of_nonneg zero_lt_one
    (sum_nonneg fun x _ => mul_nonneg (hbase x) ((abs_nonneg _).trans (hw x)))
  have step (x : X) : c * (μ x * y x) = μ x * d x - μ x * q x + μ x * w x := by
    rw [show y x = (d x - q x + w x) / c from rfl,
        mul_left_comm, mul_div_cancel₀ _ pos.ne']
    ring
  refine ⟨fun x => div_nonneg (by linarith [hd x, (le_abs_self _).trans (hw x)]) pos.le, ?_, ?_⟩
  · apply mul_left_cancel₀ pos.ne'
    simp only [mul_sum, step, sum_add_distrib, sum_sub_distrib, hmass, hzero, sub_zero, mul_one]
    rfl
  · rw [mul_sum]
    have step' (x : X) : c * (μ x * y x * f x) =
        (μ x * d x - μ x * q x + μ x * w x) * f x := by
      rw [← mul_assoc c (μ x * y x), step]
    simp only [step', add_mul, sub_mul, sum_add_distrib, sum_sub_distrib]
    simp only [mul_sub, sum_sub_distrib] at hadj
    rw [hadj]
    ring

#print axioms dominates
#print axioms envelope
end
end FailureMix
