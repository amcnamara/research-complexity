import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureLayers

-- A basis vector of a subspace elects which coefficients of the centered
-- restriction survive. S is a single entry, and D is its projection entry.
theorem recenter (h d trace radius q s p : ℝ) :
    q*d*(d^2*h*(s-radius*p)) - d*p*(d^2*h*(trace-q*radius)) =
      h*d^3*(q*s-p*trace) := by ring

theorem hidesUniform (c z a p x m q : ℝ) :
    c*(q*(x+a*p) - (m+a*q)*p) + z = c*(q*x-m*p)+z := by ring

theorem atomCap (u norm mass L k R : ℝ)
    (hm : 0 ≤ mass) (hL : 1 ≤ L)
    (n : 1 ≤ R^2 * norm) (tested : L*mass*norm ≤ 2*k*u) :
    mass ≤ R^2*(2*k*u) := by
  have h : 0 ≤ L*mass := mul_nonneg (by linarith) hm
  calc
    mass ≤ L*mass := by nlinarith
    _ ≤ L*mass*(R^2 * norm) := le_mul_of_one_le_right h n
    _ = R^2*(L*mass*norm) := by ring
    _ ≤ R^2*(2*k*u) := mul_le_mul_of_nonneg_left tested (sq_nonneg R)

theorem splitLow (x t e : ℝ) (hx : 0 ≤ x) (ht : 0 < t) (he : 0 ≤ e)
    (small : x ≤ t) (h : x*t ≤ e*(x+t)^2) : x ≤ 4*e*t := by
  have hh : (x+t)^2 ≤ (2*t)^2 := by nlinarith
  apply le_of_mul_le_mul_right _ ht
  nlinarith [mul_le_mul_of_nonneg_left hh he]

theorem splitHigh (x t e : ℝ) (ht : 0 < t) (he : 0 ≤ e)
    (big : t ≤ x) (h : x*t ≤ e*(x+t)^2) : t ≤ 4*e*x := by
  simpa [add_comm, mul_comm] using
    splitLow t x e ht.le (lt_of_lt_of_le ht big) he big
      (by simpa [add_comm, mul_comm] using h)

theorem outside (heavy scale err dist : ℝ)
    (h : 0 < scale) (hs : scale ≤ heavy) (hd : 0 ≤ dist)
    (bound : heavy*dist ≤ err*scale) : dist ≤ err := by
  apply le_of_mul_le_mul_right _ h
  nlinarith

theorem forced (u H a y z : ℝ) (bot : z ≤ y) (left : 0 ≤ z)
    (right : z ≤ H*a) (other : y-H*(u-a) ≤ z)
    :
    (a = 0 → z = 0) ∧ (a = u → z = y) := by
  constructor
  · intro e
    rw [e, mul_zero] at right
    exact le_antisymm right left
  · intro e
    rw [e, sub_self, mul_zero, sub_zero] at other
    exact le_antisymm bot other

end MixtureLayers
