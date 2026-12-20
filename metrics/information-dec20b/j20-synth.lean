import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SignedFlow

/-- The adjoint recursion tested on the column R e. Here a pairs R e
with the local residual sign, b pairs R B R e, p and q pair the second
sign block with e and B R e, u and v are the child terms for e and B R e. -/
theorem residual (a b p q u v err l : ℝ) :
    (err + (a-b) + l/2*q + v) - u =
    err + l/2*p + ((a-b) - l/2*(p-q) - (u-v)) := by ring

theorem slack (e d p l k : ℝ) (hl : 0 ≤ l) (hk : 1 ≤ k)
    (he : |e| ≤ k*l/4) (hd : |d| ≤ k*l) (hp : |p| ≤ 1) :
    |e+l/2*p+d| ≤ 2*k*l := by
  have hu := mul_le_mul_of_nonneg_left (abs_le.mp hp).2 hl
  have hv := mul_le_mul_of_nonneg_left (abs_le.mp hp).1 hl
  have hw := mul_le_mul_of_nonneg_right hk hl
  rw [abs_le] at he hd ⊢
  constructor <;> linarith

/-- A local approximation multiplied by the induction factor. -/
theorem path (a c u v err m : ℝ) (hm : 1 ≤ m) (hu : 0 ≤ u)
    (h : |c-a| ≤ err*a)
    (lo : v ≤ m*(a-u)) :
    u+v ≤ m*a ∧ (1-err)*a ≤ c := by
  constructor
  · linarith [mul_le_mul_of_nonneg_right hm hu]
  · linarith [(abs_le.mp h).1]

/-- Near equality of the scalar support functions allows a sign jump.
Here p, q are the two tilted pairings, with their difference controlled by u. -/
theorem jump (p q u : ℝ) (h : |p-q| ≤ 2*u) :
    abs (|p| - (|p|+|q|)/2) ≤ u := by
  have h1 := (abs_abs_sub_abs_le_abs_sub p q).trans h
  rw [abs_le] at h1 ⊢
  constructor <;> linarith

#print axioms residual
#print axioms slack
#print axioms path
#print axioms jump
end SignedFlow
