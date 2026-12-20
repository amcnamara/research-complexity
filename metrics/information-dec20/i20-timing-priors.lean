import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace PriorGap
open Real

/-- The product witness has equal forward payload charges on both classes.
The erasure probability at a long request is one half. -/
theorem payload (w k : ℝ) :
    w * ((1/2 + (1/2)*(1/2))*k) + (1-w)*((1/2)*(1/2)*(3*k)) = 3*k/4 := by
  ring

theorem binaryLog : 84 < (53:ℝ) * (log 3 / log 2) := by
  have h := Real.log_lt_log (by norm_num : (0:ℝ) < 2^84)
    (by norm_num : (2:ℝ)^84 < 3^53)
  rw [Real.log_pow, Real.log_pow] at h
  rw [← mul_div_assoc, lt_div_iff₀ (Real.log_pos (by norm_num : (1:ℝ) < 2))]
  norm_num at h
  exact h

/-- The upper bound on the entropy at active leaves comes from
predicting request probability 2/3 on total mass d. -/
theorem prediction (d a : ℝ) :
    (1/3)*(a-1)+(d-1/3)*a = d*a-1/3 := by ring

theorem gap (k d f r : ℝ) (hk : 0 < k)
    (forward : k * (3/8 + 3*d/4) ≤ f)
    (reverse : (3/4) * ((log 3 / log 2 - 2/3) - d*(log 3 / log 2) + 1/3) ≤ r)
    (cap : r ≤ 1 - (3/4)*(log 3 / log 2 - 2/3)) :
    37*k/48 < f := by
  have ha : 0 < log 3 / log 2 := by linarith [binaryLog]
  have hd : 19/36 < d := by
    by_contra! he
    linarith [binaryLog, mul_le_mul_of_nonneg_right he ha.le]
  linarith [mul_lt_mul_of_pos_left hd hk]

theorem excess (k f : ℝ) (h : 37*k/48 < f) :
    k/48-1 < f-(3*k/4+1) := by linarith

#print axioms payload
#print axioms binaryLog
#print axioms prediction
#print axioms gap
#print axioms excess
end PriorGap
