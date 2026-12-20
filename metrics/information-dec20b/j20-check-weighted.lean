import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WeightCheck
open Real

/-- A tangent bound charges the observed norm in every step.
No second derivative or pointwise lower bound on the error density. -/
theorem gain (θ z : ℝ) (ht : 0 < θ) (hu : θ ≤ 1/2)
    (hz : 0 ≤ z) (hs : θ*z ≤ 1) :
    θ*(z/2-2) ≤ log (1-θ+θ*z) := by
  have hp : 0 < 1-θ := by linarith
  have hn : 0 ≤ θ*z := mul_nonneg ht.le hz
  have hq : 0 < 1+θ*z := by linarith
  have a := log_le_sub_one_of_pos (inv_pos.mpr hp)
  rw [log_inv] at a
  have b := log_le_sub_one_of_pos (inv_pos.mpr hq)
  rw [log_inv] at b
  have ca : (1-θ)⁻¹ ≤ 1+2*θ := by
    rw [inv_eq_one_div, div_le_iff₀ hp]
    nlinarith
  have cb : (1+θ*z)⁻¹ ≤ 1-θ*z/2 := by
    rw [inv_eq_one_div, div_le_iff₀ hq]
    nlinarith [mul_le_mul_of_nonneg_left hs hn]
  have lower : (1-θ)*(1+θ*z) ≤ 1-θ+θ*z := by
    linarith [mul_nonneg ht.le hn]
  have c := log_le_log (mul_pos hp hq) lower
  rw [log_mul hp.ne' hq.ne'] at c
  linarith

/-- An approximate Gram controls ratios of diagonal quadratic forms.
a,b are true and observed numerators, v,w are traces. -/
theorem ratio (a b v w L x y : ℝ) (hv : 0 < v) (hw : 0 < w)
    (ha : 0 ≤ a) (hm : a ≤ L*v) (hx : |a-b| ≤ x) (hy : |w-v| ≤ y) :
    |a/v-b/w| ≤ (x+L*y)/w := by
  have nonneg := div_nonneg ha hv.le
  have scaled : a/v ≤ L := (div_le_iff₀ hv).mpr hm
  have step := mul_le_mul scaled hy (abs_nonneg _) (nonneg.trans scaled)
  have id : (a/v-b/w)*w = (a-b)+(a/v)*(w-v) := by
    rw [sub_mul, div_mul_cancel₀ _ hw.ne', mul_sub, div_mul_cancel₀ _ hv.ne']
    ring
  rw [le_div_iff₀ hw, show |a/v-b/w| * w = |(a/v-b/w)*w| by rw [abs_mul, abs_of_pos hw], id]
  have tr := abs_add_le (a-b) (a/v*(w-v))
  rw [abs_mul, abs_of_nonneg nonneg] at tr
  linarith

#print axioms gain
#print axioms ratio
end WeightCheck
