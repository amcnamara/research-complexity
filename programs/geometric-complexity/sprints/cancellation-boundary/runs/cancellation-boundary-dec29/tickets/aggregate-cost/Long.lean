import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AggregateLong

/-- Actual value before taking the fractional part. The discrepancy is integral
    when k and h are integers. e carries the sign of the longitude convention. -/
theorem chart (k e r h η : ℚ) (hk : k ≠ 0) (rel : 2*k + 225*e*r = 1)
    (sign : η^2 = 1) :
    (η*15/k) * (η*15*e*r*h) = h/k - 2*h := by
  field_simp
  linear_combination 225*e*r*h * sign + h * rel

theorem recovery (p a b t w : ℚ) (hp : p ≠ 0) (h : p*t = w*a+b) :
    w * (a/p) + b/p = t := by
  field_simp
  linarith

/-- Once the cofactor estimate is available, the new row escapes the span. -/
theorem escape (s d c p v : ℚ) (hs : 0 < s) (hd : 0 < d)
    (jump : d*c*p^2 < s) (reading : s^2 ≤ d*v) :
    ¬ (v ≤ c*s*p^2) := by
  intro h
  have h₁ := mul_le_mul_of_nonneg_left h hd.le
  have h₂ := mul_lt_mul_of_pos_right jump hs
  linarith

/-- Size after b additional scales. The product of the scales is P. -/
theorem scaleBound (P : ℕ → ℕ) (a : ℕ) (ha : 1 ≤ a) (init : P 0 = 1)
    (step : ∀ i, P (i+1) ≤ a * (P i)^3) (b : ℕ) :
    P b ≤ a^(4^b) := by
  induction b with
  | zero => simpa [init] using ha
  | succ i ih =>
    calc
      _ ≤ a * (P i)^3 := step i
      _ ≤ a * (a^(4^i))^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ih _)
      _ = a^(1+4^i*3) := by rw [pow_add, pow_one, pow_mul]
      _ ≤ a^(4^(i+1)) := by
        apply Nat.pow_le_pow_right ha
        rw [pow_succ]
        have h : 0 < (4:ℕ)^i := Nat.pow_pos (by decide)
        omega

#print axioms chart
#print axioms recovery
#print axioms escape
#print axioms scaleBound
end AggregateLong
