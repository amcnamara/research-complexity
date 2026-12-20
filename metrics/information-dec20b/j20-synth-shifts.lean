import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShiftedTotals

/-- The normalized centered factors obey a quadratic identity for either bit. -/
theorem bit {R : Type*} [CommRing R] (x z : R) (hx : x*x=x) :
    (x-z)^2 = (1-2*z)*(x-z) + z*(1-z) := by
  calc
    _ = x*x - 2*x*z + z^2 := by ring
    _ = _ := by rw [hx]; ring

/-- Dividing the generating polynomial by its independent-site value. -/
theorem divide {R : Type*} [CommRing R] (x z a b : R)
    (hb : (1-a*z)*b=a) :
    (1-a*z)*(1-b*(x-z)) = 1-a*x := by
  rw [mul_sub, mul_one, ← mul_assoc, hb]
  ring

/-- Scaling cancels the potentially small n-j at the top of the ladder. -/
theorem scale {R : Type*} [CommRing R] (n j c d e r s t u v : R)
    (hc : (n-j)*e = -j*(u*d+v*c))
    (hs : (j+1)*t=(n-j)*s) (hr : j*s=(n-j+1)*r) :
    (j+1)*(t*e) = -j*u*(s*d) - (n-j+1)*v*(r*c) := by
  calc
    _ = ((j+1)*t)*e := by ring
    _ = s*((n-j)*e) := by rw [hs]; ring
    _ = -j*u*(s*d) - (j*s)*v*c := by rw [hc]; ring
    _ = _ := by rw [hr]; ring

/-- Majorant for the scaled recurrence after dividing by j+1. -/
theorem majorant (j : ℕ) (x a b w : ℝ) (hx : 0 ≤ x)
    (ha : a ≤ (3+x)^j) (hb : b ≤ (3+x)^(j+1))
    (hw : w ≤ 3*b + x^2*a) :
    w ≤ (3+x)^(j+2) := by
  calc
    _ ≤ 3*(3+x)^(j+1) + x^2*(3+x)^j :=
      hw.trans (add_le_add (mul_le_mul_of_nonneg_left hb (by norm_num))
        (mul_le_mul_of_nonneg_left ha (sq_nonneg x)))
    _ ≤ _ := by
      have h : 0 ≤ x * (3+x)^j := mul_nonneg hx (pow_nonneg (by linarith) _)
      rw [pow_succ _ (j+1), pow_succ _ j]
      linarith

/-- Cauchy growth leaves exponential decay beyond the removed modes. -/
theorem tail (l K t : ℝ) (hl : 4*K+2 ≤ l) (ht : 0 ≤ t) :
    2*K*t - l*t/2 ≤ -t := by
  linarith [mul_le_mul_of_nonneg_right hl ht]

#print axioms bit
#print axioms divide
#print axioms scale
#print axioms majorant
#print axioms tail
end ShiftedTotals
