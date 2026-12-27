import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! AM-GM step for repeated occurrences of two distinct counts. -/
namespace MeanPowers

theorem pointwise (a b : ℕ) (hb : 1 ≤ b) (hab : b ≤ a)
    (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (a:ℝ)*x*y ≤ x^a*y^b + ((a:ℝ)-b)*y + (b-1:ℝ) := by
  have d : (0:ℝ) ≤ (a:ℝ)-b := sub_nonneg.mpr (by exact_mod_cast hab)
  have c : (0:ℝ) ≤ b-1 := sub_nonneg.mpr (by exact_mod_cast hb)
  have h := Real.log_le_sub_one_of_pos (show 0 < x^a*y^b / (x*y) by positivity)
  have i := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (show 0 < y / (x*y) by positivity)) d
  have j := mul_le_mul_of_nonneg_left
    (Real.log_le_sub_one_of_pos (show 0 < 1 / (x*y) by positivity)) c
  rw [Real.log_div (by positivity) (by positivity), Real.log_mul (by positivity)
    (by positivity), Real.log_mul hx.ne' hy.ne', Real.log_pow, Real.log_pow] at h
  rw [Real.log_div hy.ne' (by positivity), Real.log_mul hx.ne' hy.ne'] at i
  rw [Real.log_div one_ne_zero (by positivity), Real.log_mul hx.ne' hy.ne',Real.log_one] at j
  have k := add_le_add (add_le_add h i) j
  have le : 0 ≤ x^a*y^b / (x*y) - 1 + ((a:ℝ)-b)*(y/(x*y)-1)
      + ((b:ℝ)-1)*(1/(x*y)-1) := by
    linarith only [k]
  field_simp at le
  rw [le_div_iff₀ (mul_pos hx hy), zero_mul] at le
  linarith only [le]

#print axioms pointwise
end MeanPowers
