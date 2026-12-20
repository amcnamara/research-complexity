import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharpCoefficient

/-- At a tight profile the two first variations sum to two bits. -/
theorem logSlope {t : ℝ} (h : 1/3 < t) :
    Real.log ((2/3)/(t-1/3)) + Real.log (2*(t-1/3)/(1/3)) =
      2 * Real.log 2 := by
  have ht : 0 < t-1/3 := by linarith
  have hp : 0 < (2/3)/(t-1/3) := by positivity
  have hq : 0 < 2*(t-1/3)/(1/3) := by positivity
  rw [← Real.log_mul hp.ne' hq.ne']
  have he : (2/3)/(t-1/3) * (2*(t-1/3)/(1/3)) = (2:ℝ)^2 := by
    generalize hm : t - 1/3 = x at ht ⊢
    field_simp
    ring
  rw [he, Real.log_pow]
  norm_num

/-- Per-mask weights of the actual and the reference inside law. -/
theorem weightDiff {t b r a θ p : ℝ} (ht : 0 < t) (hb : b < 1)
    (hp : 0 < p) :
    (θ+(1-θ)*(t-b)/(1-b))/t -
    ((1-r/t)*(1-θ)/(1-b) + (r/t)*a/p) =
    (((1-r)*θ-(b-r))/(1-b)-r*a/p)/t := by
  have h : 0 < 1-b := by linarith
  field_simp
  ring

theorem combine {d μ R j delta slack weight : ℝ}
    (hw : 1 ≤ weight)
    (hd : 0 ≤ delta + slack)
    (chain : 2/3*d+j+delta-d*μ ≤ R+slack)
    (dual : weight*(1/3-j-2*μ) ≤ delta+slack) :
    2/3*d+1/3-R ≤ (d+2)*μ+2*slack := by
  rcases le_total (j+2*μ) (1/3) with hj|hj
  · nlinarith [mul_nonneg (sub_nonneg.mpr hw) (show 0 ≤ 1/3-j-2*μ by linarith)]
  · linarith

#print axioms logSlope
#print axioms weightDiff
#print axioms combine
end SharpCoefficient
