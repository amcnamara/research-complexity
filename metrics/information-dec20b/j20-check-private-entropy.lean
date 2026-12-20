import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace EntropyCheck
open Finset

/-- Revealing one independent group at a time telescopes the
coordinate variance budgets, even with signed conditional means. -/
theorem reveal (q v : ℝ) (j : ℕ) :
    (∑ k ∈ range j, v * (q^2 + v)^k * (q^2)^(j-1-k)) =
      (q^2 + v)^j - (q^2)^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [sum_range_succ, Nat.add_sub_cancel, Nat.sub_self, pow_zero, mul_one]
    have h : (∑ k ∈ range j, v * (q^2 + v)^k * (q^2)^(j-k)) =
        (∑ k ∈ range j, v * (q^2 + v)^k * (q^2)^(j-1-k)) * q^2 := by
      rw [sum_mul]
      apply sum_congr rfl
      intro k hk
      have hkj := mem_range.mp hk
      rw [show j - k = j - 1 - k + 1 by omega, pow_succ (q^2) (j-1-k), ← mul_assoc]
    rw [h, ih, pow_succ (q^2+v) j, pow_succ (q^2) j]
    ring

theorem kernel (t z : ℝ) (h : 0 < 1 + t*z) :
    (1+z)*z/(1+t*z) - (z + (1-t)*z^2 - t*(1-t)*z^3) =
      z^4 * (t^2*(1-t)/(1+t*z)) := by
  field_simp
  ring

theorem bounded (t z : ℝ) (ht : 0 ≤ t) (hu : t < 1) (hz : -1 ≤ z) :
    0 ≤ t^2*(1-t)/(1+t*z) ∧ t^2*(1-t)/(1+t*z) ≤ t^2 := by
  have hl : 1 - t ≤ 1 + t*z := by nlinarith [mul_le_mul_of_nonneg_left hz ht]
  have hd : 0 < 1 + t*z := by linarith
  exact ⟨div_nonneg (mul_nonneg (sq_nonneg t) (by linarith)) hd.le,
    (div_le_iff₀ hd).mpr (mul_le_mul_of_nonneg_left hl (sq_nonneg t))⟩

#print axioms reveal
#print axioms kernel
#print axioms bounded
end EntropyCheck
