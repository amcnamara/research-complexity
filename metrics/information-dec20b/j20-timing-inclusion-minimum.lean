import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinimumPrice

/-- A one-row perturbation prices the row divergence in the residual channel. -/
theorem residual (C d q e h : ℝ)
    (identity : (1-h)*C+h*d ≤ C+e+q) : h*(d-C) ≤ e+q := by
  linarith

/-- Restore a row with strict original slack by common scaling. -/
theorem slack (orig adjusted C err g w : ℝ)
    (a : orig ≤ C-g) (b : adjusted ≤ C+err)
    (h : err ≤ w*g) (pos : 0 ≤ w) (ub : w ≤ 1) (he : 0 ≤ err) :
    w*orig+(1-w)*adjusted ≤ C := by
  nlinarith only [mul_le_mul_of_nonneg_left a pos,
    mul_le_mul_of_nonneg_left b (sub_nonneg.mpr ub), h, mul_nonneg pos he]

/-- Quadratic absorption of the uncertain probability mass. -/
theorem absorb (x z a : ℝ) :
    a*(2*x*z-a*x^2) ≤ z^2 := by
  nlinarith only [sq_nonneg (a*x-z)]

/-- Mix a cheaper independent experiment with the exact endpoint. -/
theorem blend (e t R gap r : ℝ) (ht : 0 ≤ t)
    (hr : r ≤ R-gap) (price : t*(R-r) ≤ e) :
    t*gap ≤ e := by
  linarith only [mul_le_mul_of_nonneg_left hr ht, price]

/-- Pay the raw excess only on the annulus on which discount is available. -/
theorem shell (a t g v B b : ℝ)
    (disc : B-b ≤ a*v) (depth : a*v ≤ t*g) :
    B-t*g ≤ b := by
  linarith

#print axioms residual
#print axioms slack
#print axioms absorb
#print axioms blend
#print axioms shell
end MinimumPrice
