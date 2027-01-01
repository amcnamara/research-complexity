import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureProfiles
open Finset

/-- At a separated threshold both child vectors have their claimed values.
    k is the reciprocal of the separation fraction. -/
theorem clamp (x lo hi v r k : ℝ)
    (xl : lo ≤ x) (xh : x ≤ hi) (kr : k*r = 1) (hk : 0 ≤ k)
    (gap : r*(hi-lo) ≤ |x-v|) :
    (min x (lo + k*max 0 (v-x)) = if x ≤ v then x else lo) ∧
    (max x (hi - k*max 0 (x-v)) = if x ≤ v then hi else x) := by
  by_cases h : x ≤ v
  · rw [abs_of_nonpos (sub_nonpos.mpr h)] at gap
    have hb := mul_le_mul_of_nonneg_left gap hk
    rw [← mul_assoc, kr, one_mul] at hb
    rw [if_pos h, if_pos h, max_eq_right (sub_nonneg.mpr h),
      max_eq_left (sub_nonpos.mpr h), mul_zero, sub_zero, max_eq_right xh]
    exact ⟨min_eq_left (by linarith), rfl⟩
  · have hv := le_of_not_ge h
    rw [abs_of_nonneg (sub_nonneg.mpr hv)] at gap
    have hb := mul_le_mul_of_nonneg_left gap hk
    rw [← mul_assoc, kr, one_mul] at hb
    rw [if_neg h, if_neg h, max_eq_right (sub_nonneg.mpr hv),
      max_eq_left (sub_nonpos.mpr hv), mul_zero, add_zero, min_eq_right xl]
    exact ⟨rfl, max_eq_left (by linarith)⟩

/-- A first wrong turn has enough penalty to pay a disagreement even
    if every other turn costs zero. -/
theorem firstWrong (K k r xi R d P x y v : ℝ)
    (hk : 0 ≤ K) (hr : 0 ≤ r) (scale : K*r*xi = k)
    (proj : xi*d ≤ |x-y|) (interval : |x-y| ≤ R)
    (gap : r*R ≤ |x-v|) (turn : |x-v| ≤ P) :
    0 ≤ K*P - k*d := by
  apply sub_nonneg.mpr
  rw [← scale, mul_assoc, mul_assoc]
  exact mul_le_mul_of_nonneg_left
    ((mul_le_mul_of_nonneg_left (proj.trans interval) hr).trans (gap.trans turn)) hk

variable {I H : Type} [Fintype I] [Fintype H]

/-- Zero-extend absent alternatives and dependencies; the triangular
    condition is needed for positive mass and attainment, not this identity. -/
theorem exactLoss (B W : I → ℝ) (z φ : I → H → ℝ) (c : I → H → I → ℝ)
    (total : ∀ i, ∑ h, z i h = B i + ∑ j, ∑ h, c j h i * z j h) :
    (∑ j, ∑ h, z j h * (W j - φ j h - ∑ i, c j h i * W i)) =
      (∑ i, B i * W i) - ∑ j, ∑ h, z j h * φ j h := by
  have swap :
      (∑ j, ∑ h, z j h * ∑ i, c j h i * W i) =
      ∑ i, (∑ j, ∑ h, c j h i * z j h) * W i := by
    simp only [mul_sum, sum_mul]
    conv_lhs =>
      arg 2
      ext j
      rw [sum_comm]
    rw [sum_comm]
    refine sum_congr rfl ?_
    intro i _
    refine sum_congr rfl ?_
    intro j _
    refine sum_congr rfl ?_
    intro h _
    ring
  simp only [mul_sub, sum_sub_distrib]
  rw [swap]
  have hw : (∑ j, ∑ h, z j h * W j) =
      (∑ j, B j * W j) + ∑ i, (∑ j, ∑ h, c j h i * z j h) * W i := by
    rw [← sum_add_distrib]
    refine sum_congr rfl ?_
    intro j _
    rw [← sum_mul, total, add_mul]
  rw [hw]
  ring

/-- An arbitrary signed change in prescribed mass is controlled by
    the bounds on all later nonnegative variables. -/
theorem capacity (z c : I → H → ℝ) (U b : I → ℝ)
    (hz : ∀ j h, 0 ≤ z j h) (hu : ∀ j, ∑ h, z j h ≤ U j)
    (hb : ∀ j, 0 ≤ b j) (hc : ∀ j h, |c j h| ≤ b j) :
    |∑ j, ∑ h, c j h * z j h| ≤ ∑ j, U j * b j := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro j _
  refine (abs_sum_le_sum_abs _ _).trans ?_
  apply le_trans _ (mul_le_mul_of_nonneg_right (hu j) (hb j))
  rw [sum_mul]
  refine sum_le_sum ?_
  intro h _
  rw [abs_mul, abs_of_nonneg (hz j h), mul_comm]
  exact mul_le_mul_of_nonneg_left (hc j h) (hz j h)

/-- After selecting a test for a mixture, the same terminal assignment
    is used for every mask with positive weight. -/
theorem payLabel (w e : I → ℝ) (K k P d : ℝ) (avg : ∑ i, w i * e i = d)
    (h : k*d ≤ K*P) :
    0 ≤ K*P - k*d ∧ (K*P - k*d) + ∑ i, w i * (k*e i) = K*P := by
  constructor
  · exact sub_nonneg.mpr h
  · have heq : (∑ i, w i * (k*e i)) = k*d := by
      rw [← avg, mul_sum]
      refine sum_congr rfl ?_
      intro i _
      ring
    rw [heq]
    ring

#print axioms clamp
#print axioms firstWrong
#print axioms exactLoss
#print axioms capacity
#print axioms payLabel
end MixtureProfiles
