import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Homogeneous

/-- Least significant digits first. The coefficient of x is the signed
    binary numerator divided by the radix power at every step. -/
noncomputable def load (x : ℝ) : List ℝ → ℝ
  | [] => 0
  | d :: l => (load x l + d*x)/2

def number : List ℝ → ℝ
  | [] => 0
  | d :: l => number l + d * 2^l.length

theorem digit (x : ℝ) (l : List ℝ) :
    load x l * 2^l.length = number l * x := by
  induction l with
  | nil => simp [load, number]
  | cons d l ih =>
    rw [load, number, List.length_cons, pow_succ]
    linarith only [ih]

/-- Event mass after rounding and homogeneous scaling. -/
theorem eventMass (a r : ℝ) (ha : 0 ≤ a) (hr : 1/2 ≤ r) :
    a/4 ≤ a*r^2 := by
  have : 1/4 ≤ r^2 := by nlinarith
  nlinarith only [mul_le_mul_of_nonneg_left this ha]

/-- Two-cell Cauchy bound, allowing either candidate mass to vanish. -/
theorem twoCell (p q a b : ℝ) (h : p^2+q^2 = 1) :
    (p*a+q*b)^2 ≤ a^2+b^2 := by
  calc
    _ ≤ (p^2+q^2)*(a^2+b^2) := by
      nlinarith only [sq_nonneg (p*b-q*a)]
    _ = _ := by rw [h, one_mul]

/-- a and b are target-weighted affinities within the event and its complement. -/
theorem price (p q a b m w t : ℝ) (h : p^2+q^2 = 1)
    (hm : w/4 ≤ m) (ha : a^2 ≤ m*(1-t^2/4)) (hb : b^2 ≤ 1-m) :
    (p*a+q*b)^2 ≤ 1-w*t^2/16 := by
  refine le_trans (twoCell p q a b h) ?_
  nlinarith only [ha, hb, mul_le_mul_of_nonneg_right hm (sq_nonneg t)]

#print axioms digit
#print axioms eventMass
#print axioms twoCell
#print axioms price
end Homogeneous
