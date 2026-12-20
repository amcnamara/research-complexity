import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace BlankSignal

/-- First-order response with R = exp(kq) times the nonblank mass. -/
theorem response (R p z : ℝ) (hp : 0 < p) (hR : 1 < R)
    (h : 1-p*z = R*p*(1-z)) :
    z = (R-1/p)/(R-1) := by
  rw [eq_div_iff (by linarith : R-1 ≠ 0)]
  field_simp
  linarith

/-- The growth of R outruns the Bernoulli curvature even at small q. -/
theorem slope (R t : ℝ) (hr : 1 < R) (ht : Real.log R ≤ t) :
    R-1 < t*(R+1) := by
  have hp : 0 < R := by linarith
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [Real.log_inv] at h
  have key : 1 - R⁻¹ ≤ t := by linarith
  have k : R-1 ≤ t*R := by
    have fact := mul_le_mul_of_nonneg_right key hp.le
    rw [sub_mul, inv_mul_cancel₀ hp.ne', one_mul] at fact
    exact fact
  have pos : 0 < t := lt_of_lt_of_le (Real.log_pos hr) ht
  linarith

/-- Sign of the scaled curvature derivative after division
by its strictly positive factor. -/
theorem decreasing (q R t : ℝ) (hq : 0 < q) (hu : q < 1)
    (hr : 1 < R) (ht : Real.log R ≤ t) :
    (1-2*q)*(R-1) - (1-q)*t*(R+1) < 0 := by
  have h := mul_lt_mul_of_pos_left (slope R t hr ht)
    (sub_pos.mpr hu)
  nlinarith

theorem budget (m z rho e C f : ℝ)
    (hc : 0 < C) (hz : 0 < z)
    (cap : m*C ≤ f) (forced : rho*e ≤ m*z) :
    rho*e*C ≤ f*z := by
  linarith only [mul_le_mul_of_nonneg_right cap hz.le,
                 mul_le_mul_of_nonneg_right forced hc.le]

#print axioms response
#print axioms slope
#print axioms decreasing
#print axioms budget
end BlankSignal
