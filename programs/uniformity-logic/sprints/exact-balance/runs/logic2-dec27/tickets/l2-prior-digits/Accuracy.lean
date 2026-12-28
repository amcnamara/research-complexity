import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DigitPrior

/-- Reflecting a horizontal interval reverses and complements its carries. -/
theorem reflect (a b p q u v : ℤ)
    (ha : -1 ≤ a ∧ a ≤ 2) (hb : -1 ≤ b ∧ b ≤ 2)
    (h : p * u - q * v = b - a) :
    (-1 ≤ 1 - b ∧ 1 - b ≤ 2) ∧ (-1 ≤ 1 - a ∧ 1 - a ≤ 2) ∧
    p * u - q * v = (1 - a) - (1 - b) ∧
    (1 - b ≤ 0 ↔ 1 ≤ b) := by
  omega

/-- The two classes of left carries have sizes x and y.
    The right classes have sizes y and x by reflection. -/
theorem seam (x y M : ℤ) (hm : M ≤ y * x + x * y) :
    2 * M ≤ (x + y)^2 := by
  nlinarith [sq_nonneg (x - y)]

/-- The binary timer bounds the actual count more tightly than 2^j. -/
theorem spare (j H : ℕ) (hj : 2 ≤ j) (hh : H ≤ 2 ^ (j / 4)) :
    2 * H + 1 ≤ 2 ^ j := by
  have hk : j / 4 + 2 ≤ j := by omega
  have hp := Nat.pow_le_pow_right (by decide : 0 < 2) hk
  rw [pow_add] at hp
  have hp' : 0 < 2 ^ (j / 4) := Nat.pow_pos (by decide)
  omega

/-- A = actual factor times the common denominator, z = estimate numerator.
    P is the exact product times that same denominator. -/
theorem nearest (A z H t P : ℤ) (hp : P = H * A)
    (hh : 0 ≤ H) (ht : 2 * H + 1 ≤ t)
    (he : t * |z - A| < A) :
    2 * |P - H * z| < z := by
  have h₁ : (2 * H + 1) * |z - A| < A :=
    lt_of_le_of_lt (mul_le_mul_of_nonneg_right ht (abs_nonneg _)) he
  have h₂ : A - z ≤ |z - A| := by
    rw [abs_sub_comm]
    exact le_abs_self _
  rw [hp, ← mul_sub, abs_mul, abs_of_nonneg hh, abs_sub_comm A z]
  linarith

#print axioms reflect
#print axioms seam
#print axioms spare
#print axioms nearest

end DigitPrior
