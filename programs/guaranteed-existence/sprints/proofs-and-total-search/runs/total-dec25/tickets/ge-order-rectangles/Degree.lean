import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace AlternatingRectangle

/-- Full difference of r Boolean increments to the number of other
winning rows. The second argument counts rows already winning. -/
noncomputable def shareDiff : ℕ → ℕ → ℝ
  | 0, t => 1 / ((t : ℝ) + 1)
  | r+1, t => shareDiff r (t+1) - shareDiff r t

/-- Finite difference of the reciprocal share in (20), scaled by
the denominator. One Boolean increment is the whole second row product. -/
theorem differenceFormula (r t : ℕ) :
    shareDiff r t * ((r+t+1).factorial : ℝ) =
      (-1 : ℝ)^r * r.factorial * t.factorial := by
  induction r generalizing t with
  | zero =>
    simp only [shareDiff, Nat.zero_add, Nat.factorial_succ, Nat.factorial_zero,
      Nat.cast_mul, Nat.cast_add, Nat.cast_one, pow_zero]
    have h : (t : ℝ) + 1 ≠ 0 := by positivity
    field_simp
  | succ r ih =>
    rw [shareDiff, sub_mul, show r+1+t+1 = r+(t+1)+1 by omega, ih (t+1)]
    rw [show r+(t+1)+1 = (r+t+1)+1 by omega, Nat.factorial_succ (r+t+1),
        Nat.cast_mul, ← mul_assoc, mul_right_comm (shareDiff r t), ih t, pow_succ]
    simp only [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one]
    ring

/-- Taking the full difference on the n cell variables of the second row
annihilates the constant part and leaves one difference in its product.
There are n-2 further increments from the constant rows. -/
theorem nonzeroShare (r : ℕ) :
    shareDiff r 0 * ((r : ℝ)+1) = (-1 : ℝ)^r := by
  apply mul_right_cancel₀ (show (r.factorial : ℝ) ≠ 0 by positivity)
  simpa [Nat.factorial_succ, mul_assoc] using differenceFormula r 0

/-- Cost in (22) including the extra edge of the circuit relation. -/
theorem chordBudget (d k n : ℕ) (hn : 2 ≤ n) (hc : 2 ≤ k)
    (hc' : k ≤ n) (hd : d ≤ 2*n-1) :
    (d+1)+(k-2) ≤ 3*n-2 := by omega

#print axioms differenceFormula
#print axioms nonzeroShare
#print axioms chordBudget
end AlternatingRectangle
