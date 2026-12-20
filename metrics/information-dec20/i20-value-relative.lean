import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RelativeTags

/-- The two possible upper bounds on the predictable endpoint's
second moment combine with the degree bound, uniformly in the edge mass. -/
theorem degree (t v b : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1)
    (hv : 2*v ≤ t+t^2) (hb : b ≤ t/2) (hc : 3*b ≤ 1) :
    2*t/3 ≤ 2*t-v-b := by
  by_cases h : t ≤ 2/3
  · nlinarith only [hv,hb,mul_nonneg ht (sub_nonneg.mpr h)]
  · nlinarith only [hv,hc,mul_nonneg
      (show 0 ≤ t-2/3 by linarith) (sub_nonneg.mpr hu)]

/-- Aggregation of the listed-endpoint bound after edge thinning. -/
theorem impurity (w t z A : ℝ) (hw : 0 ≤ w)
    (ht : 999*w/1000 ≤ t) (hz : z ≤ w/1000)
    (hA : A ≤ 1-(2/3-1/1000)*t+2*z) : A ≤ 1-65*w/100 := by
  linarith

/-- The scaled squared information bound leaves a strict slope margin. -/
theorem slope (w : ℝ) (hw : 0 < w) (hu : w ≤ 1) :
    (1-65*w/100)*(1+2*(w/1000)) <
      (1-32*w/100)^2*(1-w/1000) := by
  nlinarith only [hw, sq_nonneg w, mul_nonneg (sq_nonneg w) (sub_nonneg.mpr hu)]

/-- A two-tag branch gains at least 0.707 of the singleton slope.
Here v bounds the mass that needs two candidates. -/
theorem upperGain (w v a : ℝ) (hw : 0 < w) (hv : 0 ≤ v)
    (hv' : v ≤ w+2*(w/100000)) (ha : 0 ≤ a) (ha' : 1 ≤ 2*a^2) :
    1-294*w/1000 < 1-v+v*a := by
  have lower : 707/1000 ≤ a := by
    by_contra! h
    nlinarith only [ha',mul_pos (sub_pos.mpr h) (show 0 < 707/1000+a by linarith)]
  linarith [mul_le_mul_of_nonneg_left lower hv]

#print axioms degree
#print axioms impurity
#print axioms slope
#print axioms upperGain
end RelativeTags
