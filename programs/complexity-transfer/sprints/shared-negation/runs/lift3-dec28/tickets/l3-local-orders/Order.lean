import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LocalOrders

/-- On each admissible answer pair, the positive combination of the
three restricted separators takes the required values. -/
theorem glue (a b : Bool)
    (p q r p' q' r' : Bool)
    (row0 : a = false → p = true ∧ q = true) (row1 : a = true → r = true)
    (col0 : b = false → p' = false) (col1 : b = true → q' = false ∧ r' = false) :
    ((p && q) || (a && r)) = true ∧ ((p' && q') || (b && r')) = false := by
  cases a <;> cases b <;> simp_all

theorem mass {h v D t ρ : ℝ} (hv : 0 < v) (hh : 0 ≤ h)
    (stars : v*t ≤ D) (shift : h*(ρ-t) ≤ D) :
    h*ρ/(1+h/v) ≤ D := by
  have hp : 0 < 1+h/v := add_pos_of_pos_of_nonneg one_pos (div_nonneg hh hv.le)
  apply (div_le_iff₀ hp).mpr
  rw [mul_add, mul_one, ← mul_div_assoc]
  have h1 : h*t ≤ D*h/v := by
    apply (le_div_iff₀ hv).mpr
    linarith [mul_le_mul_of_nonneg_right stars hh]
  linarith

/-- Components of the second-kind polynomial recurrence.
Index zero is 0 and index one is 1, so index m is V_{m-1}. -/
theorem polynomial (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1)
    (u : ℕ → ℝ) (zero : u 0 = 0) (one : u 1 = 1)
    (rec : ∀ j, u (j+2) = 2*x*u (j+1) - u j) :
    ∀ m : ℕ, (u m)^2 ≤ (m : ℝ)^2 ∧ (1-x)*(u m)^2 ≤ 1 := by
  have inv : ∀ m : ℕ, (u (m+1))^2 + (u m)^2 - 2*x*u (m+1)*u m = 1 := by
    intro m
    induction m with
    | zero => simp [zero, one]
    | succ m h =>
      rw [rec m]
      linarith
  have ray : 0 ≤ 1-x^2 := by nlinarith
  have lim : ∀ m : ℕ, (u m)^2 ≤ (m : ℝ)^2 := by
    intro m
    induction m with
    | zero => simp [zero]
    | succ m h =>
      have dif : (u (m+1) - x * u m)^2 ≤ 1 := by
        linarith [inv m, mul_nonneg ray (sq_nonneg (u m))]
      have prv : (x * u m)^2 ≤ (m : ℝ)^2 := by
        linarith [mul_nonneg ray (sq_nonneg (u m))]
      have both := sq_nonneg ((m : ℝ)*(u (m+1) - x*u m) - x*u m)
      have mid : 2 * (u (m+1) - x*u m) * (x*u m) ≤ 2*(m : ℝ) := by
        by_cases z : m = 0
        · simp [z, zero]
        have pos : (0 : ℝ) < m := Nat.cast_pos.mpr (Nat.pos_of_ne_zero z)
        apply le_of_mul_le_mul_left _ pos
        linarith [mul_le_mul_of_nonneg_left dif (sq_nonneg (m : ℝ))]
      rw [Nat.cast_succ]
      linarith
  intro m
  refine ⟨lim m, ?_⟩
  linarith [inv m, sq_nonneg (u (m+1) - x*u m),
    mul_nonneg (show 0 ≤ x-x^2 by nlinarith) (sq_nonneg (u m))]

#print axioms glue
#print axioms mass
#print axioms polynomial
end LocalOrders
