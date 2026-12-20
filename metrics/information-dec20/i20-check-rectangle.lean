import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RectangleCheck

def gap (n : ℕ) (x : ℝ) : ℝ := x^n - 1 - (n:ℝ)*(x-1)

theorem step (n : ℕ) (x : ℝ) :
    gap (n+1) x = x*gap n x + (n:ℝ)*(x-1)^2 := by
  unfold gap
  rw [pow_succ, Nat.cast_add, Nat.cast_one]
  ring

theorem weak (n : ℕ) (x : ℝ) (hx : 0 ≤ x) :
    (n:ℝ)*(x-1)^2 ≤ gap (n+1) x := by
  induction n with
  | zero => simp [gap]
  | succ n ih =>
    rw [step (n+1)]
    have hh : 0 ≤ gap (n+1) x := le_trans (mul_nonneg (Nat.cast_nonneg n) (sq_nonneg _)) ih
    linarith only [mul_nonneg hx hh]

theorem strong (n : ℕ) (x : ℝ) (hx : 1 ≤ x) :
    (n:ℝ)*(n+1)*(x-1)^2 ≤ 2*gap (n+1) x := by
  induction n with
  | zero => simp [gap]
  | succ n ih =>
    rw [step (n+1)]
    have hh : 0 ≤ gap (n+1) x := le_trans (mul_nonneg (Nat.cast_nonneg n)
      (sq_nonneg _)) (weak n x (by linarith))
    push_cast
    nlinarith only [ih, mul_nonneg (sub_nonneg.mpr hx) hh]

theorem absorb (c k u v : ℝ) (hc : 0 < c) (hk : 0 ≤ k) (large : 2 ≤ c^2*k) :
    k*u*v ≤ c*(k/2*u^2 + k^2/4*v^2) := by
  apply le_of_mul_le_mul_left _ hc
  nlinarith only [mul_nonneg hk (sq_nonneg (c*u-v)),
    mul_nonneg (sub_nonneg.mpr large) (mul_nonneg hk (sq_nonneg v))]

#print axioms weak
#print axioms strong
#print axioms absorb
end RectangleCheck
