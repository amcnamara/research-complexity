import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace InputOverlap

-- Comparison of the two curvature densities on an interior interval.
theorem overlap (a z x y : ℝ) (ha : 0 < a)
    (hz : a / 2 ≤ z) (hw : a / 2 ≤ 1-z)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    a * (x*y) ≤ 2 * min x y * ((1-z)*x+z*y) := by
  have cx : a/2 * x ≤ (1-z)*x := mul_le_mul_of_nonneg_right hw hx
  have cy : a/2 * y ≤ z*y := mul_le_mul_of_nonneg_right hz hy
  have ux : 0 ≤ (1-z)*x := le_trans (by positivity) cx
  have uy : 0 ≤ z*y := le_trans (by positivity) cy
  rcases le_total x y with h | h
  · rw [min_eq_left h]
    nlinarith [mul_le_mul_of_nonneg_left cy hx, mul_nonneg hx ux]
  · rw [min_eq_right h]
    nlinarith [mul_le_mul_of_nonneg_left cx hy, mul_nonneg hy uy]

-- Away from the prior, the cross entropy estimate and Pinsker suffice.
theorem tail (a h d k : ℝ) (hh : 0 ≤ h)
    (pin : a^2 ≤ 2*d) (cross : a*k ≤ h) :
    a^3*k ≤ 2*h*d := by
  nlinarith [mul_le_mul_of_nonneg_left cross (sq_nonneg a),
    mul_le_mul_of_nonneg_left pin hh]

-- Rate of one label, with b = 2^(-j).
theorem label (t b a h raw paid j : ℝ)
    (hraw : 0 ≤ raw) (hj : 0 ≤ j+2)
    (scale : b*raw ≤ t) (entropy : h ≤ 2*b*(j+2))
    (cond : a^3*paid ≤ 2*h*raw) :
    a^3*paid ≤ 4*t*(j+2) := by
  nlinarith [mul_le_mul_of_nonneg_right scale hj,
    mul_le_mul_of_nonneg_right entropy hraw]

theorem sumLabels (t : ℝ) (J : ℕ) :
    ∑ k ∈ Finset.range J, 4*t*((k:ℝ)+3) = 2*t*J*((J:ℝ)+5) := by
  induction J with
  | zero => simp
  | succ j ih =>
    rw [Finset.sum_range_succ, ih]
    push_cast
    ring

#print axioms overlap
#print axioms tail
#print axioms label
#print axioms sumLabels
end InputOverlap
