import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! Local inequalities for the sparse weighted tree. The positive update
changes the predicted mass of its test set from a to 1/2. -/

namespace IncidenceUpdate
open Real

theorem increase (a v : ℝ) (ha : 0 < a) (small : a ≤ 1/8) (hit : 1 ≤ v) :
    log (1/(4*a)) ≤ v * log (1/(2*a)) - (1/2-a) := by
  have hu : 0 ≤ log (1/(2*a)) := log_nonneg
    ((le_div_iff₀ (by positivity : 0 < 2*a)).mpr (by linarith))
  have h := mul_le_mul_of_nonneg_right hit hu
  have hl : 1/2 ≤ log 2 := by
    have b := log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 2⁻¹)
    rw [log_inv] at b
    linarith
  have he : 1/(4*a) = 1/(2*a)/2 := by field_simp; ring
  rw [he, log_div (by positivity) (by norm_num)]
  linarith

theorem small_costs (a : ℝ) (ha : 0 < a) (small : a ≤ 1/8) :
    exp (-(6*a)) + exp (-(6 * log (1/(4*a)))) ≤ 1 := by
  have first : exp (-(6*a)) ≤ 1-3*a := by
    rw [exp_neg, inv_eq_one_div, div_le_iff₀ (exp_pos _)]
    have h := mul_le_mul_of_nonneg_left (add_one_le_exp (6*a))
      (by linarith : 0 ≤ 1-3*a)
    nlinarith [mul_nonneg ha.le (show 0 ≤ 1/8-a by linarith)]
  have eq : exp (-(6 * log (1/(4*a)))) = (4*a)^6 := by
    rw [one_div, log_inv]
    ring_nf
    convert exp_nat_mul (log (4*a)) 6 using 1
    · congr 1
      ring
    · rw [exp_log (by positivity : 0 < 4*a)]
      ring
  rw [eq]
  have h := pow_le_pow_of_le_one (by positivity : 0 ≤ 4*a)
    (by linarith) (by decide : 2 ≤ 6)
  nlinarith [mul_nonneg ha.le (show 0 ≤ 1/8-a by linarith)]

theorem half (a : ℝ) (big : 1/8 ≤ a) :
    exp (-(6*a)) ≤ 1/2 := by
  rw [exp_neg, inv_eq_one_div, div_le_iff₀ (exp_pos _)]
  have b : (9/8 : ℝ) ≤ exp a := by linarith [add_one_le_exp a]
  have q := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 9/8) b 6
  rw [← exp_nat_mul] at q
  norm_num at q
  linarith

theorem large_costs (a b : ℝ) (big : 1/8 ≤ a) (ab : a ≤ b) :
    exp (-(6*a)) + exp (-(6*b)) ≤ 1 := by
  linarith [half a big, half b (big.trans ab)]

#print axioms increase
#print axioms small_costs
#print axioms large_costs
end IncidenceUpdate
