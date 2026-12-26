import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace EqualCopies
open Finset

/-- Integer counts force at least a quarter of their displacement
from a nearest integer into squared error against the fractional target. -/
theorem nearest (p q : ℕ) (x : ℝ) (near : |x-q| ≤ 1/2) :
    |(p : ℝ)-q| ≤ 4*((p : ℝ)-x)^2 := by
  have h := abs_le.mp near
  rcases lt_trichotomy p q with hp|hp|hp
  · have g : (p : ℝ)+1 ≤ q := by exact_mod_cast hp
    rw [abs_of_nonpos (by linarith)]
    nlinarith only [sq_nonneg (2*(x-p)-1), h.1, g]
  · subst p
    rw [sub_self, abs_zero]
    exact mul_nonneg (by norm_num) (sq_nonneg _)
  · have g : (q : ℝ)+1 ≤ p := by exact_mod_cast hp
    rw [abs_of_nonneg (by linarith)]
    nlinarith only [sq_nonneg (2*(p-x)-1), h.2, g]

theorem group (s : Finset ℕ) (f : ℕ → ℕ) (q : ℕ) (x : ℝ)
    (near : |x-q| ≤ 1/2) :
    |(∑ i ∈ s, (f i : ℝ)) - s.card*(q : ℝ)| ≤
      4 * ∑ i ∈ s, ((f i : ℝ)-x)^2 := by
  rw [← nsmul_eq_mul, ← sum_const, ← sum_sub_distrib, mul_sum]
  exact (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => nearest (f i) q x near)

theorem root (s e a : ℝ) (hs : 1 ≤ s) (he : 0 ≤ e) (ha : 0 ≤ a)
    (bound : s^2 ≤ e + 4*a^2) : s ≤ 4*(e+a) := by
  by_contra! h
  have h1 : 4*a ≤ s := by linarith
  have h2 : (4*a)^2 ≤ s^2 := by
    rw [pow_two, pow_two]
    exact mul_self_le_mul_self (by linarith) h1
  nlinarith only [h2, bound, hs, h, ha]

/-- A target mass 1/(2*m) cannot be met by any denominator l ≤ m,
even after reducing its target by a factor z in [1/2,1].
All denominators have been cleared. -/
theorem halfCopy (m l z : ℝ) (p : ℕ) (hl : 0 < l) (hm : l ≤ m)
    (lo : 1/2 ≤ z) (hi : z ≤ 1) :
    l ≤ |2*l*z - 4*m*p| := by
  by_cases h : p = 0
  · subst p
    apply le_trans _ (le_abs_self _)
    simp only [Nat.cast_zero, mul_zero, sub_zero]
    nlinarith only [mul_le_mul_of_nonneg_left lo hl.le]
  · have hp : (1 : ℝ) ≤ p := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr h
    have hmul := mul_le_mul_of_nonneg_left hp (hl.le.trans hm)
    apply le_trans _ (neg_le_abs _)
    nlinarith only [hm, hmul, mul_le_mul_of_nonneg_left hi hl.le, hl]

#print axioms nearest
#print axioms group
#print axioms root
#print axioms halfCopy
end EqualCopies
