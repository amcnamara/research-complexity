import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RelativeMixing

theorem cap (c u v w a b : ℝ) (hc : 0 ≤ c) (hv : 0 ≤ v)
    (hw : w ≤ c * u * v) (ha : u/2 ≤ a) (hb : b ≤ 3*w/2) :
    b ≤ 3*c*a*v := by
  linarith only [hb, hw, mul_le_mul_of_nonneg_right ha (mul_nonneg hc hv)]

theorem shift (c p u v t : ℝ) (ht : 0 < t) (hv : v = p / t)
    (hw : u ≤ c * p) : u/t ≤ c*v := by
  rw [hv, ← mul_div_assoc]
  exact div_le_div_of_nonneg_right hw ht.le

theorem recenter (a p x y : ℝ) (ha : 0 < a)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (h1 : x ≤ a*p) (h2 : y ≤ a*p) :
    p/2 ≤ p + (x-y)/(2*a) ∧ p + (x-y)/(2*a) ≤ 3*p/2 := by
  have ht : 0 < 2*a := mul_pos (by exact zero_lt_two) ha
  have hl : -p/2 ≤ (x-y)/(2*a) := (le_div_iff₀ ht).mpr (by linarith)
  have hu : (x-y)/(2*a) ≤ p/2 := (div_le_iff₀ ht).mpr (by linarith)
  constructor <;> linarith

theorem jordan (k : ℕ) (n : ℝ) :
    ((1/2:ℝ)^k + k * (1/2:ℝ)^k * 2 * n) / 2 + (1/2:ℝ)^k * n =
    (1/2:ℝ)^(k+1) + ((k+1 : ℕ) : ℝ) * (1/2:ℝ)^k * n := by
  rw [pow_succ, Nat.cast_add, Nat.cast_one]
  ring

#print axioms cap
#print axioms shift
#print axioms recenter
#print axioms jordan

end RelativeMixing
