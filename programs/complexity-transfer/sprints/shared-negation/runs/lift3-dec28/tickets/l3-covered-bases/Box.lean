import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! The two steps of the growing, unequal-sided box bound and the
exponents in the singleton and reduction counts. -/
namespace CoveredBox
open Finset

/-- z is the chance of success conditional on all the other choices.
The finite contexts are uniform. bad bounds the discarded diagonals. -/
theorem duplicate {X : Type*} [Fintype X] (z : X → ℝ) (p next bad : ℝ)
    (pos : 0 < (Fintype.card X : ℝ))
    (avg : (∑ x, z x) = Fintype.card X * p)
    (joint : (∑ x, z x ^ 2) ≤ Fintype.card X * (next + bad)) :
    p ^ 2 - bad ≤ next := by
  have cs := sum_mul_sq_le_sq_mul_sq univ (fun _ : X ↦ (1:ℝ)) z
  simp only [one_mul, one_pow, sum_const, card_univ, nsmul_eq_mul, mul_one, avg] at cs
  have h := cs.trans (mul_le_mul_of_nonneg_left joint (le_of_lt pos))
  apply sub_le_iff_le_add.mpr
  apply le_of_mul_le_mul_left _ (show 0 < (Fintype.card X : ℝ)^2 by positivity)
  rw [← mul_pow]
  convert h using 1
  ring

/-- Loss on duplicating coordinate i is bounded by a^(2^i), calibrated
by making the later coordinates larger than the earlier ones. -/
theorem boxes (a : ℝ) (p loss : ℕ → ℝ) (g : ℕ)
    (ha : 0 < a) (start : 2*a ≤ p 0)
    (step : ∀ i < g, (p i)^2 - loss (i+1) ≤ p (i+1))
    (small : ∀ i < g, loss (i+1) ≤ a^(2^(i+1))) :
    0 < p g := by
  have strong : ∀ i ≤ g, 2*a^(2^i) ≤ p i := by
    intro i
    induction i with
    | zero => simpa using fun _ : 0 ≤ g ↦ start
    | succ i ih =>
      intro h
      have lt : i < g := h
      have sq := pow_le_pow_left₀ (by positivity) (ih (Nat.le_of_lt lt)) 2
      have pw : a^(2^(i+1)) = (a^(2^i))^2 := by rw [pow_succ, pow_mul]
      have hl := small i lt
      rw [pw] at hl ⊢
      nlinarith [step i lt, sq_nonneg (a^(2^i))]
  exact lt_of_lt_of_le (by positivity) (strong g le_rfl)

/-- A repeat probability at most 2^(k-q) at each of half the
positions, with at most 2^a choices of those positions. -/
theorem repeat_exponent (k q a : ℕ) (wide : 2*k+4 ≤ q) :
    4*a + 2*a*k + a*q ≤ 2*a*q := by
  nlinarith [Nat.mul_le_mul_left a wide]

/-- A fixed bank's union over masks, given at least 2^g points per
true fiber, after clearing the denominator four. -/
theorem repeat_union (M N q g a : ℕ) (size : 2^g ≤ a)
    (pos : 0 < M) (many : 12*M ≤ N*q*2^g) :
    4*(2*M) < N*q*a :=
  lt_of_lt_of_le (by omega : 4*(2*M) < N*q*2^g) (Nat.mul_le_mul_left _ size)

#print axioms duplicate
#print axioms boxes
#print axioms repeat_exponent
#print axioms repeat_union
end CoveredBox
