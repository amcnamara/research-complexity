import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureBoxes

open scoped BigOperators
open Finset

/-- Double one coordinate with a common random context. -/
theorem step {I J : Type*} [Fintype I] [Fintype J] [Nonempty J] (f : I → J → ℝ) :
    (𝔼 y, 𝔼 x, f x y)^2 ≤ 𝔼 y, 𝔼 a, 𝔼 b, f a y * f b y := by
  have h := expect_mul_sq_le_sq_mul_sq (univ : Finset J)
    (fun y => 𝔼 x, f x y) (fun _ => (1:ℝ))
  simp only [mul_one, one_pow, expect_const univ_nonempty] at h
  simpa only [pow_two, expect_mul_expect] using h

theorem three_steps (density first second boxes : ℝ) (a : density^2 ≤ first)
    (b : first^2 ≤ second) (c : second^2 ≤ boxes) :
    density^8 ≤ boxes := by
  have h1 : density^4 ≤ second := by
    calc
      _ = (density^2)^2 := by ring
      _ ≤ first^2 := pow_le_pow_left₀ (sq_nonneg _) a 2
      _ ≤ second := b
  calc
    _ = (density^4)^2 := by ring
    _ ≤ second^2 := pow_le_pow_left₀ (by rw [show density^4=(density^2)^2 by ring]; exact sq_nonneg _) h1 2
    _ ≤ boxes := c

/-- Many extensions allow one with small damage to a protected set. -/
theorem cheap_choice {I : Type*} (s : Finset I) (cost : I → ℝ) (u n : ℝ)
    (hu : 0 < u) (hn : 0 ≤ n) (size : u ≤ 4*(s.card : ℝ))
    (total : ∑ i ∈ s, cost i ≤ 3*n) :
    ∃ i ∈ s, cost i ≤ 12*n/u := by
  by_contra! h
  have hs : s.Nonempty := by
    rw [← card_pos]
    by_contra! h0
    have h1 : (s.card : ℝ) ≤ 0 := by exact_mod_cast h0
    linarith
  have small := sum_lt_sum_of_nonempty hs h
  rw [sum_const, nsmul_eq_mul, ← mul_div_assoc, div_lt_iff₀ hu] at small
  have h1 := mul_le_mul_of_nonneg_right total hu.le
  have h2 := mul_le_mul_of_nonneg_right size hn
  linarith

/-- The excess from sampling bounds the total support weight. -/
theorem deletion (p n b loss : ℝ) (bound : p*n-loss ≤ b)
    (choice : 2*b ≤ p*n) : p*n/2 ≤ loss := by linarith

#print axioms step
#print axioms three_steps
#print axioms cheap_choice
#print axioms deletion

end MixtureBoxes
