import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Retained

-- y counts hits of the proposed support. Removing the first hit leaves
-- a square controlled by available pairs, including the zero-hit case.
theorem excess (y : ℝ) (hy : y = 0 ∨ 1 ≤ y) :
    (max (y-1) 0)^2 ≤ y*(y-1) := by
  rcases hy with hz | h
  · subst y
    norm_num
  rw [max_eq_left (by linarith : 0 ≤ y-1)]
  nlinarith

-- p is the fraction of singleton mass retained. u is the cost of one hit.
-- Q bounds the normalized factorial moment and v bounds the weight variance.
theorem share (n v j Q p u z : ℝ)
    (hn : 1 ≤ n) (hv : v ≤ 16*n) (hq : 0 ≤ Q)
    (h1 : p-u ≤ z) (hz : 0 ≤ z)
    (cs : z^2 ≤ (1+v)*Q) (pairs : n*(n-1)*Q ≤ 2*j^2) :
    (n-1)*(max (p-u) 0)^2 ≤ 34*j^2 := by
  have h : (max (p-u) 0)^2 ≤ (1+v)*Q := by
    apply le_trans _ cs
    have e := max_le h1 hz
    nlinarith [le_max_right (p-u) (0:ℝ)]
  have bound : (max (p-u) 0)^2 ≤ 17*n*Q :=
    h.trans (mul_le_mul_of_nonneg_right (by linarith) hq)
  linarith only [pairs, mul_le_mul_of_nonneg_left bound (sub_nonneg.mpr hn)]

#print axioms excess
#print axioms share
end Retained
