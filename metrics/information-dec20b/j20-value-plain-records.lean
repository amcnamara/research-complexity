import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Tactic.Linarith

namespace RecordReduction
open Real

noncomputable def psi (x : ℝ) := x * log x - x + 1

theorem psi_nonnegative (x : ℝ) (hx : 0 ≤ x) : 0 ≤ psi x := by
  rcases hx.eq_or_lt with h|h
  · simp [← h, psi]
  · have a := mul_le_mul_of_nonneg_left (one_sub_inv_le_log_of_pos h) hx
    rw [mul_sub, mul_one, mul_inv_cancel₀ h.ne'] at a
    unfold psi
    linarith

/-- Moving any nonnegative likelihood toward 1 does not raise the charge. -/
theorem shrink (x a : ℝ) (hx : 0 ≤ x) (ha : 0 ≤ a) (hb : a ≤ 1) :
    psi (a*x + (1-a)) ≤ psi x := by
  have h := convexOn_mul_log.2 (show x ∈ Set.Ici (0:ℝ) from hx)
    (show (1:ℝ) ∈ Set.Ici (0:ℝ) from Set.mem_Ici.mpr (zero_le_one : (0:ℝ) ≤ 1))
    ha (sub_nonneg.mpr hb) (show a+(1-a)=1 by ring)
  simp only [smul_eq_mul, mul_one, log_one, mul_zero, add_zero] at h
  have d := mul_nonneg (sub_nonneg.mpr hb) (psi_nonnegative x hx)
  unfold psi at d ⊢
  nlinarith only [d, h]

#print axioms psi_nonnegative
#print axioms shrink
end RecordReduction
