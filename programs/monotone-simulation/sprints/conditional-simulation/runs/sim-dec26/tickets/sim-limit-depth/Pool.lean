import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Pool

open Finset

/-- One outside vertex already limits all internal neighbours.
    The same inequalities apply for either placement size. -/
theorem crossing (v s t inside outside : ℕ) (pv : 0 < v) (ps : s ≤ 2*v)
    (pt : v ≤ 2*t) (pi : 5*inside ≤ s) (po : 32*outside ≤ s) :
    inside + outside < t := by omega

/-- If the candidate clique is absent from the interior then neither
    a smaller interior clique nor one meeting the exterior can succeed. -/
theorem join (forced need t interior mixed : ℕ)
    (balance : forced+t = need) (away : mixed < t) :
    need ≤ forced + max interior mixed ↔ t ≤ interior := by omega

/-- Once all repeated reads are free, truncating a chosen strategy
    at q and restarting a second tree of depth at most c*q gives
    pointwise control by the truncated strategy length. -/
theorem restart (m q n c : ℕ)
    (early : m ≤ q → n ≤ m) (late : q < m → n ≤ q + c*q) :
    n ≤ (1+c)*min m q := by
  rw [add_mul, one_mul]
  rcases le_or_gt m q with h|h
  · rw [min_eq_left h]
    exact (early h).trans (Nat.le_add_right _ _)
  · rw [min_eq_right h.le]
    exact late h

/-- A lower bound on the normalized square-root bill implies a lower
    bound on the mass of long paths. Costs on this finite sample have
    already been divided by the square root of the cap. -/
theorem saturation {X : Type} (s : Finset X) (w b : X → ℝ)
    (pos : ∀ x ∈ s, 0 ≤ w x) (mass : ∑ x ∈ s, w x = 1)
    (unit : ∀ x ∈ s, b x ≤ 1) (a : ℝ) (ha : 0 ≤ a)
    (rich : 2*a ≤ ∑ x ∈ s, w x*b x) :
    a ≤ ∑ x ∈ s, (if a ≤ b x then w x else 0) := by
  have up : (∑ x ∈ s, w x*b x) ≤
      ∑ x ∈ s, (w x*a + (if a ≤ b x then w x else 0)) := by
    refine sum_le_sum ?_
    intro i hi
    split_ifs with h
    · have e := mul_le_mul_of_nonneg_left (unit i hi) (pos i hi)
      linarith [mul_nonneg (pos i hi) ha]
    · rw [add_zero]
      exact mul_le_mul_of_nonneg_left (le_of_not_ge h) (pos i hi)
  rw [sum_add_distrib, ← sum_mul, mass] at up
  linarith

/-- Passing a threshold in square-root cost forces at least the
    squared fraction of the query cap. -/
theorem fraction (m q a : ℝ) (mq : 0 ≤ m) (qq : 0 ≤ q) (ha : 0 ≤ a)
    (long : a*Real.sqrt q ≤ Real.sqrt m) :
    a^2*q ≤ m := by
  have z := pow_le_pow_left₀ (mul_nonneg ha (Real.sqrt_nonneg q)) long 2
  rwa [mul_pow, Real.sq_sqrt qq, Real.sq_sqrt mq] at z

#print axioms crossing
#print axioms join
#print axioms restart
#print axioms saturation
#print axioms fraction

end Pool
