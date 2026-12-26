import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Read

open Finset

/-- If a query predicate is independent of this one bit, the two
    possible answers receive the same multiplier. -/
theorem signed (p z lo hi : ℝ) :
    (1-p)*z*(0-p)*lo + p*z*(1-p)*hi = p*(1-p)*z*(hi-lo) := by
  linarith only

/-- Charge a test at both settings by the actual product draw,
    when the selection weight is unchanged. -/
theorem resample (p z a b : ℝ) (l : 1/8 ≤ p) (h : p ≤ 7/8)
    (hz : 0 ≤ z) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    z*(a+b) ≤ 8*((1-p)*z*a + p*z*b) := by
  have h0 := mul_le_mul_of_nonneg_right (show 1/8 ≤ 1-p by linarith)
    (mul_nonneg hz ha)
  have h1 := mul_le_mul_of_nonneg_right l (mul_nonneg hz hb)
  linarith only [h0,h1]

/-- Resampling both directions except the chosen edge is dominated
    by the two global directions, with the same frozen continuation. -/
theorem widen (a b c d : ℝ) (left : a ≤ b) (right : c ≤ d) :
    c-b ≤ d-a := by linarith

/-- If an endpoint has kept its transcript, its response is exactly
    the frozen one. Otherwise the unit charge covers the change. -/
theorem shifted {T : Type} [DecidableEq T] (t lo hi : T)
    (up down : T → ℝ) (up1 : up t ≤ 1) (up0 : 0 ≤ up hi)
    (dn0 : 0 ≤ down t) (dn1 : down lo ≤ 1) :
    up t - down t ≤ up hi - down lo +
      (if hi = t then 0 else 1) + (if lo = t then 0 else 1) := by
  split_ifs with a b <;> subst_vars <;> linarith

/-- A signed sum over marked positions is controlled by the absolute
    query count on an exceptional event. -/
theorem absolute {I : Type} (s : Finset I) (w d : I → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i) (cap : ∀ i ∈ s, |d i| ≤ 1) :
    |∑ i ∈ s, w i*d i| ≤ ∑ i ∈ s, w i := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i hi
  rw [abs_mul, abs_of_nonneg (pos i hi)]
  simpa using mul_le_mul_of_nonneg_left (cap i hi) (pos i hi)

#print axioms signed
#print axioms resample
#print axioms widen
#print axioms shifted
#print axioms absolute

end Read
