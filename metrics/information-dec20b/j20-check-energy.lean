import Mathlib.Algebra.Ring.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NoncommRing

namespace EnergyCheck
variable {R : Type*} [Ring R]

theorem linearPower (x : R) (hx : x*x = 0) (j : ℕ) :
    (1+x)^j = 1+(j:R)*x := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ, ih, Nat.cast_succ, mul_add, mul_one, add_mul, one_mul,
      mul_assoc, hx, mul_zero]
    noncomm_ring

/-- Modulo terms of degree above j, x is the square-zero linear
term and y is the degree-j error. Here m = 2^j.
Right division is encoded by multiplication on the right. -/
theorem cancel (x y : R) (xx : x*x = 0) (xy : x*y = 0)
    (yx : y*x = 0) (yy : y*y = 0) (m : ℕ) :
    (1 + (x+y))^m = (1+((m:R)-2)*x)*(1+2*x+(m:R)*y) := by
  have h : (x+y)*(x+y) = 0 := by
    simp [add_mul, mul_add, xx, xy, yx, yy]
  rw [linearPower _ h]
  have h'' : (m:R)*y = y*(m:R) := Nat.cast_commute m y
  have hxy : x*((m:R)*y) = 0 := by rw [h'', ← mul_assoc, xy, zero_mul]
  noncomm_ring
  simp [xx,hxy]

#print axioms linearPower
#print axioms cancel
end EnergyCheck
