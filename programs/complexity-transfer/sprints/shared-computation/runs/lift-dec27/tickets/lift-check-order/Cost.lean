import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace OrderCheck
open Real

private theorem overhead {x : ℝ} (hx : 0 ≤ x) :
    logb 2 (1+x) ≤ 2*x := by
  have h := log_le_sub_one_of_pos (by norm_num : 0 < (2:ℝ)⁻¹)
  rw [log_inv] at h
  have half : 1/2 ≤ log 2 := by norm_num at h; linarith
  rw [logb, div_le_iff₀ (by linarith : 0 < log 2)]
  nlinarith only [log_le_sub_one_of_pos (show 0 < 1+x by linarith),
    mul_le_mul_of_nonneg_right half hx]

/-- Cost of the reciprocal restriction rate. B rounds b up and d
    rounds the target exponent up. H is the column log density loss. -/
theorem rate {b B k t d H r : ℝ}
    (big : 16 ≤ b) (ceilB : b ≤ B) (upB : B ≤ b+1)
    (hk : 10 ≤ k) (ht : t ≤ k) (hH : 0 < H)
    (ceilD : d ≤ k*(b-logb 2 b-20/b)+1)
    (price : H*(1-1/B) = d+4+t*logb 2 (2*B))
    (spread : r = (1+1/b^2)*H) : r ≤ k*(b+4) := by
  have bp : 0 < b := by linarith
  have Bp : 0 < B := by linarith
  have kp : 0 < k := by linarith
  have lb : logb 2 (2*B) ≤ 1 + logb 2 b + 2*(1/b) := by
    have h := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) Bp upB
    rw [show b+1 = b*(1+1/b) by field_simp,
      logb_mul (ne_of_gt bp) (by positivity)] at h
    rw [logb_mul (by norm_num) (ne_of_gt Bp), logb_self_eq_one (by norm_num)]
    linarith only [h, overhead (by positivity : 0 ≤ 1/b)]
  have nonneg : 0 ≤ logb 2 (2*B) :=
    logb_nonneg (by norm_num) (by linarith)
  have Hle : H*(1-1/b) ≤ k*(b+1)+5 := by
    have le : 1/B ≤ 1/b := one_div_le_one_div_of_le bp ceilB
    have step := mul_le_mul_of_nonneg_right
      (show 1-1/b ≤ 1-1/B by linarith) hH.le
    have cost := mul_le_mul_of_nonneg_right ht nonneg
    have loss := mul_le_mul_of_nonneg_left lb kp.le
    have positive : 0 ≤ k/b := by positivity
    simp only [div_eq_mul_inv] at step price ceilD cost loss positive ⊢
    linarith only [step, price, ceilD, cost, loss, positive]
  have factor : 0 < 1-1/b := sub_pos.mpr ((div_lt_iff₀ bp).mpr (by linarith))
  have hc : H ≤ k*(b+3) := by
    apply le_of_mul_le_mul_right _ factor
    have f : b+1+1/2 ≤ (b+3)*(1-1/b) := by
      field_simp
      rw [div_le_div_iff₀ (by norm_num) bp]
      nlinarith
    nlinarith only [Hle, hk, mul_le_mul_of_nonneg_left f kp.le]
  rw [spread]
  apply (mul_le_mul_of_nonneg_left hc (by positivity : 0 ≤ 1+1/b^2)).trans
  rw [mul_left_comm]
  apply mul_le_mul_of_nonneg_left _ kp.le
  field_simp
  rw [div_le_iff₀ (by positivity)]
  nlinarith

/-- Independent allowance for k rounding, the lost fresh coordinates
    and the fixed cap constant. Uses the weaker log loss 10/b. -/
theorem rowCost {m a b k t d C r : ℝ}
    (ap : 0 < a) (bl : b = logb 2 a) (big : 16 ≤ b)
    (rp : 0 < r) (tp : 0 ≤ t) (tk : t ≤ k)
    (scale : a*b ≤ m) (ceilK : k*a ≤ m+a)
    (ceilD : d ≤ k*(b-logb 2 b-20/b)+1)
    (rc : r ≤ k*(b+4))
    (fresh : (k-t)*b ≤ k/b) (slack : 4+logb 2 C ≤ 9*k/b) :
    d+3+logb 2 C ≤ t*logb 2 (m/r) := by
  have bp : 0 < b := by linarith
  have km : k*a ≤ m*(1+1/b) := by
    have h := (le_div_iff₀ bp).mpr scale
    simp only [div_eq_mul_inv] at h ⊢
    linarith only [h,ceilK]
  have ratio : a / (b * (1+1/b) * (1+4/b)) ≤ m/r := by
    rw [div_le_div_iff₀ (by positivity) rp]
    have aux : b*(1+4/b) = b+4 := by field_simp
    have h := mul_le_mul_of_nonneg_right km (by positivity : 0 ≤ b+4)
    calc
      _ ≤ a*(k*(b+4)) := mul_le_mul_of_nonneg_left rc ap.le
      _ = k*a*(b+4) := by ring
      _ ≤ m*(1+1/b)*(b+4) := h
      _ = _ := by rw [← aux]; ring
  have lr : b-logb 2 b-10/b ≤ logb 2 (m/r) := by
    have h := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) (by positivity) ratio
    rw [logb_div ap.ne' (by positivity), ← bl, logb_mul (by positivity) (by positivity),
      logb_mul bp.ne' (by positivity)] at h
    have one := overhead (by positivity : 0 ≤ 1/b)
    have four := overhead (by positivity : 0 ≤ 4/b)
    simp only [div_eq_mul_inv] at h one four ⊢
    linarith only [h,one,four]
  have diff : (k-t)*(b-logb 2 b-10/b) ≤ k/b := by
    have nonneg : 0 ≤ logb 2 b := logb_nonneg (by norm_num) (by linarith)
    exact (mul_le_mul_of_nonneg_left (by linarith [show 0 < 10/b by positivity] :
      b-logb 2 b-10/b ≤ b) (sub_nonneg.mpr tk)).trans fresh
  have total := mul_le_mul_of_nonneg_left lr tp
  simp only [div_eq_mul_inv] at total diff ceilD slack ⊢
  linarith only [total, diff, ceilD, slack]

#print axioms OrderCheck.rate
#print axioms OrderCheck.rowCost
end OrderCheck
