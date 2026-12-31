import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Nat

namespace Thinning

/-- Reducing the codimension by one. This identity remains valid
    at codimension zero and above the range of the binomial. -/
theorem decrement (r k : ℕ) :
    r * (choose r k - choose (r-1) k) = k * choose r k := by
  cases r with
  | zero =>
    cases k <;> simp
  | succ r =>
    cases k with
    | zero => simp
    | succ k =>
      rw [Nat.succ_sub_one, choose_succ_succ, Nat.add_sub_cancel, succ_mul_choose_eq]
      exact Nat.mul_comm _ _

/-- Conditional on a prefix and on the retained span, the chance p
    of decreasing its deficiency r satisfies d p >= theta r. -/
theorem step (r k : ℕ) (d p theta : ℚ)
    (hd : 0 < d) (h : theta * r ≤ d * p) :
    p * choose (r-1) k + (1-p) * choose r k ≤
      (1-theta*k/d) * choose r k := by
  have inc : choose (r-1) k ≤ choose r k := by
    cases r with
    | zero => exact le_rfl
    | succ r => exact choose_le_succ r k
  have diff : 0 ≤ (choose r k : ℚ) - choose (r-1) k :=
    sub_nonneg.mpr (by exact_mod_cast inc)
  have drop := congrArg (Nat.cast : ℕ → ℚ) (decrement r k)
  rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_sub inc] at drop
  have aux := mul_le_mul_of_nonneg_right h diff
  rw [mul_assoc theta, drop] at aux
  have bound : theta * k / d * choose r k ≤ p * (choose r k - (choose (r-1) k : ℚ)) := by
    rw [div_mul_eq_mul_div, div_le_iff₀ hd]
    linarith
  linarith

#print axioms decrement
#print axioms step

end Thinning
