import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace PrivatePilot

-- Conditional second moment minus square of first moment.
theorem variance (Z d h : ℝ) (hZ : 0 < Z) (conc : h*Z ≤ d^2) :
    (Z+h)/Z-(d/Z)^2 ≤ 1 := by
  field_simp
  rw [div_le_iff₀ (mul_pos hZ (sq_pos_of_pos hZ))]
  nlinarith [mul_le_mul_of_nonneg_right conc hZ.le]

-- Cauchy on the projected additive statistic.
theorem projection (energy cap : ℝ)
    (h : energy^2 ≤ cap*energy) (hc : 0 ≤ cap) : energy ≤ cap := by
  apply le_of_not_gt
  intro hh
  nlinarith [mul_pos (sub_pos.mpr hh) (lt_of_le_of_lt hc hh)]

-- Paired siblings transform to opposite signed increments.
theorem pair (a b c d : ℝ) :
    (d-b)^2 + (a-c)^2 + (b-d)^2 + (c-a)^2 ≤ 4*(a^2+b^2+c^2+d^2) := by
  nlinarith [sq_nonneg (a+c), sq_nonneg (b+d)]

-- Variance and message penalties in (18).
theorem leading (x b h g y trace penalty : ℝ)
    (bg : 0 ≤ b) (gg : 1 ≤ g)
    (hm : penalty ≤ (h+2)*b) (ht : trace ≤ b) (hy : y ≤ 120*b*g)
    (mgf : x ≤ penalty + (y+trace)/(2*g)) :
    x ≤ (h+65)*b := by
  have hv : (y+trace)/(2*g) ≤ 61*b := by
    rw [div_le_iff₀ (by linarith : 0 < 2*g)]
    nlinarith [mul_nonneg bg (sub_nonneg.mpr gg)]
  linarith

-- Extreme binary postprocessing coefficients reproduce the original success.
theorem rescale (a u v p : ℝ) (h : 2*a < 1) (hu : u < v) :
    let w := a+(1-2*a)*(p-u)/(v-u)
    (1-w)*(u-a*(v-u)/(1-2*a)) + w*(v+a*(v-u)/(1-2*a)) = p := by
  have pos : 0 < 1-2*a := by linarith
  have range : 0 < v-u := by linarith
  dsimp
  field_simp
  ring

#print axioms variance
#print axioms projection
#print axioms pair
#print axioms leading
#print axioms rescale
end PrivatePilot
