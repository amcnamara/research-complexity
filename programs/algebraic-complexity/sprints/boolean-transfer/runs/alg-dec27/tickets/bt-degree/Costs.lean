import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- The lengths are real upper bounds on integer counts. No scalars in this
   file are used as constants in the binary-field circuits. -/
namespace FourLabels
open Finset

theorem strictSaving : 4 + 4 * Real.sqrt 6 < 16 := by
  have h : Real.sqrt 6 < 3 :=
    (Real.sqrt_lt (by norm_num) (by norm_num)).mpr (by norm_num)
  linarith

/-- (10) from the two simultaneous lengths, including a possible leftover bit. -/
theorem cost {t h : ℕ} (e : ℕ) (ht : h ≤ t) {R S : ℝ}
    (s0 : 0 ≤ S)
    (r : R ≤ 4 ^ e * t.choose h * 16 ^ h)
    (s : S ≤ 4 ^ e * t.choose h * 16 ^ (t-h) * 6 ^ h) :
    Real.sqrt (R*S) ≤ 4 ^ e * (4 + 4 * Real.sqrt 6) ^ t := by
  have block : ((4 * Real.sqrt 6) ^ h) ^ 2 = (16 : ℝ) ^ h * 6 ^ h := by
    rw [← pow_mul, Nat.mul_comm, pow_mul, mul_pow _ _ 2, Real.sq_sqrt (by norm_num),
        mul_pow]
    norm_num
  have single : ((4 : ℝ) ^ (t-h)) ^ 2 = (16 : ℝ) ^ (t-h) := by
    rw [← pow_mul, Nat.mul_comm, pow_mul]
    norm_num
  have coeff : (4 * Real.sqrt 6) ^ h * 4 ^ (t-h) * t.choose h ≤
      (4 + 4 * Real.sqrt 6) ^ t := by
    rw [add_comm (4 : ℝ), add_pow]
    exact single_le_sum (f := fun i => (4 * Real.sqrt 6) ^ i * 4 ^ (t-i) * t.choose i)
      (fun _ _ => by positivity) (mem_range.mpr (Nat.lt_succ_of_le ht))
  refine le_trans ?_ (mul_le_mul_of_nonneg_left coeff (by positivity : (0 : ℝ) ≤ 4^e))
  apply (Real.sqrt_le_left (by positivity)).mpr
  refine le_trans (mul_le_mul r s s0 (by positivity)) ?_
  apply le_of_eq
  rw [mul_pow _ _ 2, mul_pow _ _ 2, mul_pow _ _ 2, block, single]
  ring

#print axioms cost
#print axioms strictSaving
end FourLabels
