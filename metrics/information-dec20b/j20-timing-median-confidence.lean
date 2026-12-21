import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace MedianConfidence

-- A clipped increment can certify the minimax upper bound.
theorem clipped (z a : ℝ) : min z a ≤ max (-a) (min z a) :=
  le_max_right _ _

theorem odd (z a : ℝ) (ha : 0 ≤ a) :
    max (-a) (min (-z) a) = -(max (-a) (min z a)) := by
  simp only [min_def, max_def]
  split_ifs <;> linarith

-- Apply log x ≤ x - 1 to the reciprocal. The signed term will cancel.
theorem reciprocal (z : ℝ) (hz : -(1/2) ≤ z) :
    -Real.log (1+z) ≤ -z + 2*z^2 := by
  have pos : 0 < 1+z := by linarith
  have h := Real.log_le_sub_one_of_pos (inv_pos.mpr pos)
  rw [Real.log_inv] at h
  refine h.trans ?_
  rw [sub_le_iff_le_add, inv_eq_one_div, div_le_iff₀ pos]
  nlinarith [mul_nonneg (show 0 ≤ 1+2*z by linarith) (sq_nonneg z)]

theorem paired (κ a p m logp logm vp vm : ℝ)
    (hp : logp ≤ κ-a+2*p) (hm : logm ≤ κ+a+2*m)
    (pbd : p ≤ κ+2*vp) (mbd : m ≤ κ+2*vm) :
    (logp+logm)/2 ≤ 3*κ + 4*((vp+vm)/2) := by
  linarith

theorem gaussian (r d l entropy z smoothed direct : ℝ)
    (hr : 0 < r)
    (smooth : direct ≤ smoothed + d*l/4)
    (penalty : entropy ≤ r*d*l/4)
    (mgf : r*smoothed ≤ entropy + z)
    (bound : z ≤ r*d*l/2) :
    direct ≤ d*l := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith [mul_le_mul_of_nonneg_left smooth hr.le]

#print axioms clipped
#print axioms odd
#print axioms reciprocal
#print axioms paired
#print axioms gaussian
end MedianConfidence
