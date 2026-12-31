import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonRemoval
open Finset

/-- The combined cost hypothesis gives the scalar minimum inequality. -/
theorem interval (J u v : ℝ) (pos : 0 < J) (ord : u < v)
    (minimal : J ≤ J / (v - u)) : v - u ≤ 1 := by
  have step := (le_div_iff₀ (sub_pos.mpr ord)).mp minimal
  exact le_of_mul_le_mul_left (by simpa using step) pos

/-- A fixed signed support contact remains a strict obstruction for all
    repetitions, even though the scale of the added body changes. -/
theorem negative (gQ gR t x : ℝ) (bad : 0 < gQ) (eq : gR = 0)
    (hx : 0 < x) :
    (1 + t) * gR - x * (gQ + t * gR) < 0 := by
  rw [eq]
  linarith [mul_pos hx bad]

/-- At any comparison inherited from the original joint factorization. -/
theorem positive (q r t : ℝ) (hq : 0 ≤ q) (hr : 0 < r) (ht : 0 ≤ t) :
    t / (1+t) ≤ (q+t*r) / ((1+t)*r) := by
  have h : 0 < 1+t := by linarith
  apply (div_le_div_iff₀ h (mul_pos h hr)).mpr
  linarith [mul_nonneg h.le hq]

/-- The upper bound on any affordable removal in the joint problem. -/
theorem cap (J t x : ℝ) (pos : 0 < J) (ht : 0 ≤ t)
    (minimal : J ≤ (1-x)*(1+t)*J) : x ≤ t / (1+t) := by
  have h : 1 ≤ (1-x)*(1+t) := le_of_mul_le_mul_right (by simpa using minimal) pos
  apply (le_div_iff₀ (by linarith : 0 < 1+t)).mpr
  linarith

#print axioms interval
#print axioms negative
#print axioms positive
#print axioms cap
end CommonRemoval
