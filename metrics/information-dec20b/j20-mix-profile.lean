import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TiltProfile
open Real Finset

/-- v is the lifted overlap mass, q is the joint proposal mass, u the
    reference mass on the same atom. A bounds log(v/u) and is nonnegative. -/
theorem keep (v q u r A δ : ℝ) (hv : 0 < v) (hvq : v ≤ q)
    (hr : 0 < r) (ha : 0 ≤ A) (hd : 0 ≤ δ) (hd' : δ ≤ 1)
    (cap : log v - log u ≤ A)
    (power : log r = (1-δ)*log q + δ*log u) :
    v - δ*(v*A) ≤ min v r := by
  apply le_min
  · exact sub_le_self _ (mul_nonneg hd (mul_nonneg hv.le ha))
  have h : -δ*A ≤ log (r/v) := by
    rw [log_div hr.ne' hv.ne', power]
    linarith [mul_le_mul_of_nonneg_left (log_le_log hv hvq) (sub_nonneg.mpr hd'),
      mul_le_mul_of_nonneg_left cap hd]
  have h' : -δ*A+1 ≤ r/v := by
    have h2 := add_one_le_exp (log (r/v))
    rw [exp_log (div_pos hr hv)] at h2
    linarith
  linarith [(le_div_iff₀ hv).mp h']

/-- Weighted divergence of the retained normalized component.
    a, b are divergences to the old component and to the reference. -/
theorem price (z a b δ : ℝ) (hz : 0 < z) (ha : 0 ≤ a) (hd : δ ≤ 1)
    (identity : (1-δ)*a+δ*b = -log z) : δ*(z*b) ≤ 1-z := by
  have h : log (1/z) ≤ 1/z-1 := log_le_sub_one_of_pos (by positivity)
  rw [log_div one_ne_zero hz.ne', log_one] at h
  have aux := (le_div_iff₀ hz).mp (show 0-log z+1 ≤ 1/z by linarith)
  linarith [congrArg (fun x : ℝ => z*x) identity,
    mul_nonneg hz.le (mul_nonneg (sub_nonneg.mpr hd) ha)]

#print axioms keep
#print axioms price
end TiltProfile
