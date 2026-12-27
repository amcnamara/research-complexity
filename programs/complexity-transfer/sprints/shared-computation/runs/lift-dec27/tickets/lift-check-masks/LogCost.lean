import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace MaskCheck

/-- Apply the logarithmic tangent inequality twice, at 1/a and s/a. -/
private theorem mixture {q s a : ℝ} (q0 : 0 ≤ q) (q1 : q ≤ 1)
    (s0 : 0 < s) (a0 : 0 < a) (mix : a = 1-q+q*s) :
    q * Real.log s ≤ Real.log a := by
  have x := Real.log_le_sub_one_of_pos (div_pos one_pos a0)
  have y := Real.log_le_sub_one_of_pos (div_pos s0 a0)
  rw [Real.log_div one_ne_zero a0.ne', Real.log_one] at x
  rw [Real.log_div s0.ne' a0.ne'] at y
  have avg : (1-q)*(1/a-1)+q*(s/a-1) = 0 := by
    field_simp
    linarith
  linarith only [avg, mul_le_mul_of_nonneg_left x (sub_nonneg.mpr q1),
    mul_le_mul_of_nonneg_left y q0]

/-- Turn the exact finite cover inequality into the requested natural log.
    Positivity of the number of terminals follows from the inequality itself. -/
theorem analytic {n h : ℕ} {q L : ℝ} (hn : 0 < (n:ℝ))
    (q0 : 0 < q) (q1 : q < 1) (chosen : 3*(n:ℝ)*q = 2*h)
    (price : (1-q^3)^n ≤ L*(1-q^2)^h) :
    4*(h:ℝ)^3/(27*(n:ℝ)^2) ≤ Real.log L := by
  have sq : 0 < 1-q^2 := by nlinarith
  have cube : 0 < 1-q^3 := by nlinarith [mul_pos q0 sq]
  have pos : 0 < L := pos_of_mul_pos_left ((pow_pos cube n).trans_le price)
    (pow_pos sq h).le
  have cover := Real.log_le_log (pow_pos cube n) price
  rw [Real.log_pow, Real.log_mul pos.ne' (pow_pos sq h).ne', Real.log_pow] at cover
  have mix := mixture q0.le q1.le sq cube (by ring)
  have cost : (h:ℝ) - (n:ℝ)*q = (h:ℝ)/3 := by linarith
  calc
    _ = ((h:ℝ)/3)*q^2 := by
      have val : q = 2*(h:ℝ)/(3*n) := (eq_div_iff (by positivity)).mpr (by linarith)
      rw [val]
      field_simp
      ring
    _ ≤ ((h:ℝ)/3)*(-Real.log (1-q^2)) :=
      mul_le_mul_of_nonneg_left (by linarith [Real.log_le_sub_one_of_pos sq]) (by positivity)
    _ = ((n:ℝ)*q-h)*Real.log (1-q^2) := by rw [← cost]; ring
    _ ≤ _ := by linarith only [cover, mul_le_mul_of_nonneg_left mix hn.le]

end MaskCheck

#print axioms MaskCheck.analytic
