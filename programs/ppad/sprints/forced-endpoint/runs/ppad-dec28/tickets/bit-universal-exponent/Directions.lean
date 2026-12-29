import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic

namespace Directions

/-- Free-coordinate directions start with exponent zero. -/
def exponent : ℕ → ℕ
  | 0 => 0
  | i+1 => 3^i

theorem gap {i j : ℕ} (h : i < j) : 2 * exponent i < exponent j := by
  cases i with
  | zero =>
    cases j with
    | zero => omega
    | succ k =>
      simp only [exponent, Nat.mul_zero]
      exact Nat.pow_pos (by decide)
  | succ i =>
    cases j with
    | zero => omega
    | succ j =>
      simp only [exponent]
      have hi : 0 < 3^i := Nat.pow_pos (by decide)
      have hj := Nat.pow_le_pow_right (by decide : 0 < 3) (show i+1 ≤ j by omega)
      rw [Nat.pow_succ] at hj
      omega

theorem strict : StrictMono exponent := by
  intro i j h
  have := gap h
  omega

/-- No two unordered pairs, including a pair with repeated indices, give
the same power in the trace polynomial. Indices are sorted within a pair. -/
theorem unique {a b c d : ℕ} (hab : a ≤ b) (hcd : c ≤ d)
    (eq : exponent a + exponent b = exponent c + exponent d) :
    a = c ∧ b = d := by
  have h1 := strict.monotone hab
  have h2 := strict.monotone hcd
  have h : b = d := by
    rcases lt_trichotomy b d with hlt | he | hgt
    · have := gap hlt
      omega
    · exact he
    · have := gap hgt
      omega
  subst d
  exact ⟨strict.injective (Nat.add_right_cancel eq), rfl⟩

theorem separate {a b c : ℕ} (hab : a < b) :
    exponent a + exponent b ≠ 2 * exponent c := by
  intro eq
  rw [Nat.two_mul] at eq
  obtain ⟨ha, hb⟩ := unique hab.le (le_refl c) eq
  omega

end Directions

#print axioms Directions.gap
#print axioms Directions.strict
#print axioms Directions.unique
#print axioms Directions.separate
