import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace VolumeLoss
open Finset

-- The harmonic-mean defect controls squared radius deviations.
theorem radius (x B : ℝ) (hx : 0 < x) (hb : x ≤ B) :
    (x-1)^2 ≤ B * (x⁻¹-1+(x-1)) := by
  have h : x*(x⁻¹-1+(x-1)) = (x-1)^2 := by
    field_simp
    ring
  exact h.ge.trans (mul_le_mul_of_nonneg_right hb
    (nonneg_of_mul_nonneg_right (h.ge.trans' (sq_nonneg (x-1))) hx))

theorem reciprocal (b : ℝ) (hb : (1:ℝ)/2 ≤ b) (hu : b ≤ 1) :
    b⁻¹-1 ≤ 2*(1-b) := by
  have h : 0 < b := by linarith
  field_simp
  rw [div_le_iff₀ h]
  nlinarith [mul_nonneg (sub_nonneg.mpr hb) (sub_nonneg.mpr hu)]

-- Linear terms under a subprobability reference: slack averages are charged once.
theorem slack {ι : Type*} (s : Finset ι) (w u z : ι → ℝ) (a B : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hn : ∑ i ∈ s, w i = 1)
    (hu : ∀ i ∈ s, 0 ≤ u i) (hz : ∀ i ∈ s, |z i| ≤ B)
    (ha : ∑ i ∈ s, w i * u i = a) :
    |∑ i ∈ s, w i*z i*(a-u i)| ≤ 2*B*a := by
  have hap : 0 ≤ a := by
    rw [← ha]
    exact sum_nonneg (fun i hi => mul_nonneg (hw i hi) (hu i hi))
  calc
    _ ≤ ∑ i ∈ s, |w i*z i*(a-u i)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, B * (w i*a + w i*u i) := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul, abs_mul, abs_of_nonneg (hw i hi)]
      have hab := abs_sub (a) (u i)
      rw [abs_of_nonneg hap, abs_of_nonneg (hu i hi)] at hab
      exact (mul_le_mul (mul_le_mul_of_nonneg_left (hz i hi) (hw i hi)) hab
        (abs_nonneg _) (mul_nonneg (hw i hi) ((abs_nonneg _).trans (hz i hi)))).trans_eq
          (by ring)
    _ = _ := by rw [← mul_sum, sum_add_distrib, ← sum_mul, hn, ha]; ring

-- Isolate the linear polar perturbation from the Gram perturbation.
theorem polar (s : ℝ) (hs : 0 ≤ s) :
    (s-1)^2 ≤ (s^2-1)^2 ∧ 2*(s-1) = (s^2-1)-(s-1)^2 := by
  constructor
  · nlinarith only [mul_nonneg (sq_nonneg (s-1)) (show 0 ≤ s^2+2*s by nlinarith)]
  · ring

#print axioms radius
#print axioms reciprocal
#print axioms slack
#print axioms polar
end VolumeLoss
