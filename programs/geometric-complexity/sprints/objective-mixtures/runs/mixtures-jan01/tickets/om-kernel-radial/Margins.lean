import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CenteredMargins

theorem mean (mu pair variance : ℝ) (h : 3 ≤ mu) (v : 0 ≤ variance)
    (second : 2*pair + mu = mu^2 + variance) : mu ≤ pair := by
  nlinarith [mul_nonneg (show 0 ≤ mu by linarith) (sub_nonneg.mpr h)]

theorem average (m t pair mu : ℝ) (ht : 1 < t) (hm : t ≤ m)
    (nonneg : 0 ≤ mu) (h : mu ≤ pair) :
    0 ≤ m*(m-1)/(t*(t-1))*pair - m/t*mu := by
  have tp : 0 < t := by linarith
  have mp : 0 < m := by linarith
  have td : 0 < t-1 := by linarith
  have md : 0 < m-1 := by linarith
  have comp : m*(m-1)*pair ≥ m*(t-1)*mu := by
    apply mul_le_mul
    · exact mul_le_mul_of_nonneg_left (sub_le_sub_right hm 1) mp.le
    · exact h
    · exact nonneg
    · exact (mul_pos mp md).le
  apply sub_nonneg.mpr
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div]
  rw [div_le_div_iff₀ tp (mul_pos tp td)]
  nlinarith [mul_le_mul_of_nonneg_right comp tp.le]

noncomputable def g (a : ℝ) := (a-1)*(a-2)/2

theorem combine (a b : ℝ) :
    g (a+b) = g b + a*b + (a*(a-1)/2-a) := by unfold g; ring

theorem cutoff (k r q w c : ℝ) (hc : c < 1) (hq : q*(1-c) ≤ r-k*c)
    (mass : r ≤ w + (k-w)*c) : q ≤ w := by
  apply le_of_mul_le_mul_right _ (sub_pos.mpr hc)
  nlinarith

#print axioms mean
#print axioms average
#print axioms combine
#print axioms cutoff
end CenteredMargins
