import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A finite law with a correction on one gate. Uniform is the target.
   The vanishing of one- and two-bit marginal errors is a premise. -/
namespace LineControl
open Finset

theorem nonnegative (u mass error : ℝ) (positive : 0 < mass)
    (small : error ≤ mass*u) : 0 ≤ u - error/mass := by
  rw [sub_nonneg, div_le_iff₀ positive, mul_comm]
  exact small

theorem restored (u raw mass : ℝ) (positive : 0 < mass) :
    raw - mass*u + mass*(u - (raw-u)/mass) = u := by
  rw [mul_sub, mul_div_cancel₀ _ positive.ne']
  ring

theorem marginal {ι : Type*} (s : Finset ι) (raw uniform : ι → ℝ) (mass : ℝ)
    (same : ∑ i ∈ s, raw i = ∑ i ∈ s, uniform i) :
    (∑ i ∈ s, (uniform i - (raw i - uniform i)/mass)) =
       ∑ i ∈ s, uniform i := by
  simp_rw [div_eq_mul_inv]
  rw [sum_sub_distrib, ← sum_mul, sum_sub_distrib, same, sub_self, zero_mul, sub_zero]

theorem noBypass (z : ℝ) (hi : z ≤ 1) (k : ℕ) :
    1 - k*z ≤ (1-z)^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ, pow_succ]
    linarith [mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hi),
      mul_nonneg (Nat.cast_nonneg (α := ℝ) k) (sq_nonneg z)]

#print axioms nonnegative
#print axioms restored
#print axioms marginal
#print axioms noBypass
end LineControl
