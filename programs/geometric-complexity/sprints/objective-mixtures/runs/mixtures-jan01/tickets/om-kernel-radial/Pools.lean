import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.NormNum

namespace RadialPools
open Finset

theorem middle (q : ℕ) : (2^q : ℕ)^2 ≤ (2*q + 1) * (2*q).choose q := by
  have hh : ∀ j, (2*q).choose j ≤ (2*q).choose q := fun j => by
    simpa using Nat.choose_le_middle j (2*q)
  rw [← pow_mul, mul_comm q 2, ← Nat.sum_range_choose]
  calc
    _ ≤ ∑ _j ∈ range (2*q+1), (2*q).choose q := sum_le_sum fun j _ => hh j
    _ = _ := by rw [sum_const, card_range, smul_eq_mul]

theorem layer (q : ℕ) (A B : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B) :
    A / ((2*q).choose q : ℝ) * (B * 2^q)
      ≤ B * (2*(q:ℝ)+1) * ((1 / 2 : ℝ)^q * A) := by
  have hc : (0:ℝ) < ((2*q).choose q : ℝ) := by
    exact_mod_cast Nat.choose_pos (show q ≤ 2*q by omega)
  have hm : ((2:ℝ)^q)^2 ≤ (2*(q:ℝ)+1) * ((2*q).choose q : ℝ) := by
    exact_mod_cast middle q
  rw [div_pow, one_pow]
  field_simp
  rw [div_le_div_iff₀ hc (show (0:ℝ) < (2:ℝ)^q by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left hm (mul_nonneg ha hb)]

theorem total (m : ℕ) :
    (∑ q ∈ range (m+1), (1 / 2 : ℝ)^q * (m.choose q : ℝ)) = (3/2 : ℝ)^m := by
  convert (add_pow (1/2 : ℝ) 1 m).symm using 1
  · simp
  · norm_num

theorem large (m q : ℕ) (hq : m ≤ 2*q) :
    (2:ℝ)^(m-q) ≤ (3/2 : ℝ)^m := by
  have hs : ((2:ℝ)^(m-q))^2 ≤ ((3/2 : ℝ)^m)^2 := by
    calc
      _ = (2:ℝ)^((m-q)*2) := (pow_mul _ _ _).symm
      _ ≤ 2^m := pow_le_pow_right₀ (by norm_num) (by omega)
      _ ≤ ((3/2 : ℝ)^2)^m := by gcongr; norm_num
      _ = _ := by rw [← pow_mul, ← pow_mul, mul_comm 2 m]
  nlinarith [show 0 ≤ (3/2:ℝ)^m by positivity]

#print axioms middle
#print axioms layer
#print axioms total
#print axioms large
end RadialPools
