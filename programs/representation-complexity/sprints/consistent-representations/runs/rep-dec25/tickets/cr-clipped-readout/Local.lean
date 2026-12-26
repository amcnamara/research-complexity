import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace LocalRotation

/-- Estimate on each irreducible after charging the dimensions to Plancherel. -/
theorem frequency (r h : ℝ) (hr : 0 ≤ r) (hh : 0 ≤ h) :
    (min 2 (r*h))^2 ≤ 2*h*r := by
  have h0 : 0 ≤ min 2 (r*h) := le_min (by norm_num) (mul_nonneg hr hh)
  rw [sq, mul_right_comm 2 h r, mul_assoc]
  exact mul_le_mul (min_le_left ..) (min_le_right ..) h0 (by norm_num)

/-- Local, adaptive choice of a polynomial in the moment estimate.
    This is applied with c = 0 outside the event of a successful cover. -/
theorem adaptive {I : Type*} (s : Finset I) (c d : I → ℝ)
    (C : ℝ) (hc : ∀ i ∈ s, |c i| ≤ C) :
    |∑ i ∈ s, c i * d i| ≤ C * ∑ i ∈ s, |d i| := by
  rw [Finset.mul_sum]
  refine (Finset.abs_sum_le_sum_abs ..).trans ?_
  apply Finset.sum_le_sum
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right (hc i hi) (abs_nonneg _)

/-- Formula (6), with u denoting the product of the three factors. -/
theorem upperClip (t u : ℝ) (h : t ≤ 1 → 0 ≤ u ∧ u ≤ 1) :
    min 1 t ≤ 1 + (t-1)*u^2 := by
  rcases le_total t 1 with ht | ht
  · rw [min_eq_right ht]
    obtain ⟨hu, hv⟩ := h ht
    have hs : 0 ≤ 1-u^2 := by nlinarith
    linarith [mul_nonneg (sub_nonneg.mpr ht) hs]
  · rw [min_eq_left ht]
    linarith [mul_nonneg (sub_nonneg.mpr ht) (sq_nonneg u)]

/-- Removing two powers of z in (7). If the unsquared product is
    1 - z*r + z^2*s, its square is 1 - 2*r*z + z^2*b. -/
theorem removeSquare (z r s : ℝ) :
    let b := 2*s + (z*s-r)^2
    1 + (z-1)*(1+(1+2*r)*z)*(1-z*r+z^2*s)^2 =
    z^2 * ((1+2*r)*(1-z*r+z^2*s)^2 + 4*r^2 - (1+2*r*z)*b) := by
  dsimp
  ring

theorem upperInverse (z u a p : ℝ) (h : 1 ≤ z) (ha : 0 ≤ a)
    (hp : z^2*p = 1 + (z-1)*(1+a*z)*u^2) :
    1 ≤ z^2*p ∧ (u = 0 → z^2*p = 1) := by
  have hz : 0 ≤ z := by linarith
  have hs : 0 ≤ (z-1)*(1+a*z)*u^2 :=
    mul_nonneg (mul_nonneg (sub_nonneg.mpr h) (by positivity)) (sq_nonneg u)
  constructor
  · linarith
  · intro hu
    rw [hp, hu]
    ring

#print axioms frequency
#print axioms adaptive
#print axioms upperClip
#print axioms removeSquare
#print axioms upperInverse
end LocalRotation
