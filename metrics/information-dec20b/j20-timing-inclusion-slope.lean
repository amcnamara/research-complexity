import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LinearSlope

/-- Bounding the convex remainder in the cancelling case. -/
theorem remainder (h l b k m : ℝ) (hm : 0 < m)
    (hpos : b < h*l) (hb : 0 < b) (bound : m*l^2 ≤ k*b) :
    m*b ≤ h^2*k := by
  apply le_of_mul_le_mul_right _ hb
  have hh : b^2 ≤ (h*l)^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hpos.le)
      (show 0 ≤ h*l+b by linarith)]
  nlinarith only [mul_le_mul_of_nonneg_left hh hm.le,
    mul_le_mul_of_nonneg_left bound (sq_nonneg h)]

/-- Enlarge the posterior shift and transverse residual by the same factor. -/
theorem enlarge (h l b b' u m ε k : ℝ) (hm : 0 ≤ ε)
    (hb : m*b ≤ k*h^2) (hnew : b' ≤ u^2*(1+ε*m)*b) :
    u^2*(h*l-b) - k*ε*(u*h)^2 ≤ (u*h)*(u*l)-b' := by
  nlinarith only [hnew, mul_le_mul_of_nonneg_left hb
    (mul_nonneg hm (sq_nonneg u))]

/-- The second atom restores both the posterior and response moments. -/
theorem backup (q q' w' ρ d d' k : ℝ)
    (hp : (1-w')*q'=ρ-w'*q)
    (hk : (ρ-w'*q)*(d'-k) = -(w'*q)*(d-k)) :
    w'*q*d+(1-w')*q'*d'=ρ*k := by
  rw [hp]
  linarith

/-- One public branch covers the indicated whole band. -/
theorem band (b u A a x r R : ℝ) (h : A ≤ b+2*u*x*R)
    (ha : a ≤ A-r) (hr : 2*u*x*R ≤ r) : a ≤ b := by
  linarith

#print axioms remainder
#print axioms enlarge
#print axioms backup
#print axioms band
end LinearSlope
