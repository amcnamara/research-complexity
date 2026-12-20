import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! A local substitute for normalization of the common mass.
The multiplier z is √(VQ) exp(k) / √K, and u = min(P,Q).
Only a log identity at strictly positive overlap points is required. -/
namespace AdaptiveReview
open Real Finset

lemma tangent {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    x * (log y - log x) ≤ y - x := by
  have h := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos hy hx)) hx.le
  rwa [log_div hy.ne' hx.ne', mul_sub x (_ / x), mul_div_cancel₀ _ hx.ne', mul_one] at h

theorem point (p q u v z k L : ℝ)
    (hu : 0 ≤ u) (up : u ≤ p) (uq : u ≤ q) (hv : 0 ≤ v)
    (support : 0 < p → 0 < v) (hz : 0 ≤ z) (active : 0 < u → 0 < z)
    (law : 0 < u → 2*k = L + 2*log z - log v - log q) :
    2*u*k ≤ u*L + 2*z-u + p*(log p-log v)+v-p := by
  rcases (hu.trans up).eq_or_lt with hp | hp
  · have h : u = 0 := by linarith
    rw [h, ← hp]
    linarith
  have hh := support hp
  rcases hu.eq_or_lt with h | h
  · rw [← h]
    linarith [tangent hp hh]
  have hq := mul_le_mul_of_nonneg_left (Real.log_le_log h uq) hu
  have h₁ := mul_le_mul_of_nonneg_left (Real.log_le_log h up) hu
  have h₂ : (p-u)*(log v-log p) ≤ v-(p-u) := by
    rcases (sub_nonneg.mpr up).eq_or_lt with ht | ht
    · rw [← ht]
      linarith
    have h₃ := mul_le_mul_of_nonneg_left (Real.log_le_log ht
      (show p-u ≤ p by linarith)) ht.le
    linarith [tangent ht hh]
  linarith only [h₁,h₂,hq,tangent h (active h),congrArg (fun w => u*w) (law h)]

#print axioms point
end AdaptiveReview
