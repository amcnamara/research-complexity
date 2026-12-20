import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SensorSupport

/-- Dominance by the background suffices on a short interval. -/
theorem midpoint (x v r : ℝ) (hx : 0 ≤ x) (hr : 0 ≤ r)
    (hr1 : r ≤ 1) (h : 4 * |v| ≤ r*x) :
    (1-r^2/4)*(x+v)^2 ≤ x*(x+2*v) := by
  have ha : 4*|v| ≤ x := h.trans (by nlinarith)
  have hm : x/2 ≤ x+v := by linarith [neg_le_abs v, abs_nonneg v]
  have hb : 2*|v| ≤ r*(x+v) := by nlinarith
  have hc := pow_le_pow_left₀ (show 0 ≤ 2*|v| by linarith [abs_nonneg v]) hb 2
  rw [mul_pow, sq_abs] at hc
  nlinarith

/-- Two fresh posterior draws differ in one fixed orientation. -/
theorem orientation (u : ℝ) (hu : 15/16 ≤ u) :
    15/62 ≤ (1+u)/2 * (1/(1+u)) * (u/(1+u)) := by
  have hp : 0 < 1+u := by linarith
  rw [show (1+u)/2 * (1/(1+u)) = (1:ℝ)/2 by field_simp; ring]
  rw [← mul_div_assoc]
  apply (le_div_iff₀ hp).mpr
  linarith

/-- Equalize different reveal chances. Conditional on the letter the
failure probability is constant. -/
theorem thinning (p q : ℝ) (hp : 0 < p) :
    1-p+p*(1-q/p) = 1-q := by
  field_simp

theorem erasure (p : ℝ) :
    (1-p)+p*(1/4) = 1-3*p/4 := by ring

#print axioms midpoint
#print axioms orientation
#print axioms thinning
#print axioms erasure
end SensorSupport
