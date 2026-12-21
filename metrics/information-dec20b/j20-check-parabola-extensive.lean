import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace ParabolaCheck
open Finset

/-- Degree bound on one side. e ranges over legal ordered pairs with
the given mask. a is the first endpoint amplitude on this side. -/
theorem repeatedMass {E A : Type} [Fintype E] [Fintype A] [DecidableEq A]
    (f : E → A) (a : A → ℝ) (d : ℝ) (hd : 0 ≤ d)
    (deg : ∀ x, ((univ.filter (fun e => f e = x)).card : ℝ) ≤ d)
    (prob : ∑ x, (a x)^2 ≤ 1) : ∑ e, (a (f e))^2 ≤ d := by
  calc
    _ = ∑ e, ∑ x, if f e = x then (a x)^2 else 0 := by simp
    _ = ∑ x, ∑ e, if f e = x then (a x)^2 else 0 := sum_comm
    _ ≤ ∑ x, d * (a x)^2 := by
      refine sum_le_sum fun x _ => ?_
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (deg x) (sq_nonneg _)
    _ ≤ d := by
      rw [← mul_sum]
      exact mul_le_of_le_one_right hd prob

/-- Each nonempty side loses a factor two by parity. Empty sides cost one. -/
def multiplicity (k : ℕ) : ℕ := 2^(k-1)

theorem oneDigit :
    (∑ k ∈ range 6, Nat.choose 5 k * multiplicity k * multiplicity (5-k)) = 272 := by
  decide

/-- Counting the smaller box for the first four registers pays no overflow. -/
theorem lastRegister (a s u : ℤ) (hs : 0 ≤ s) (hlt : s < a)
    (hu : a ≤ u) (hu' : u < 3*a) : 0 ≤ u-s ∧ u-s < 4*a := by
  constructor <;> linarith

#print axioms repeatedMass
#print axioms oneDigit
#print axioms lastRegister
end ParabolaCheck
