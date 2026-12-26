import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.Analysis.SpecialFunctions.Log.Basic

open Finset
namespace PrecisionRow

/-- Bernoulli divergence, used only at interior parameters. -/
noncomputable def kl (x y : ℝ) :=
  x * Real.log (x / y) + (1-x) * Real.log ((1-x)/(1-y))

theorem kl_chi {x y : ℝ} (hx : 0 < x) (hX : x < 1)
    (hy : 0 < y) (hY : y < 1) :
    kl x y ≤ (x-y)^2 / (y*(1-y)) := by
  have a := sub_pos.mpr hX
  have b := sub_pos.mpr hY
  unfold kl
  apply le_trans (add_le_add
    (mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos (by positivity)) hx.le)
    (mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos (by positivity)) a.le))
  apply le_of_eq
  field_simp
  ring

/-- The quadratic part left after changing the detection probability. -/
theorem mismatch {s a t r : ℝ} (hs : 0 < s) (ha : 0 ≤ a) (hr : 0 ≤ r)
    (ht : 0 < t) (hT : t < 1) :
    (s+a) * kl (s*t/(s+a)) (t/(1+r)) ≤
      t / (1-t) * ((a-r*s)^2 / (s+a)) := by
  have hsa : 0 < s+a := by positivity
  have hsr : 0 < 1+r := by positivity
  have h : 0 < 1-t := sub_pos.mpr hT
  have h' : 0 < 1+r-t := by linarith
  have hX : s*t/(s+a) < 1 := by
    rw [div_lt_one hsa]
    nlinarith
  have hY : t/(1+r) < 1 := by
    rw [div_lt_one hsr]
    linarith
  calc
    _ ≤ (s+a) * ((s*t/(s+a)-t/(1+r))^2 / (t/(1+r)*(1-t/(1+r)))) :=
      mul_le_mul_of_nonneg_left (kl_chi (by positivity) hX (by positivity) hY) hsa.le
    _ = t / (1+r-t) * ((a-r*s)^2 / (s+a)) := by
      rw [show 1-t/(1+r) = (1+r-t)/(1+r) by field_simp]
      field_simp
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_right
      (div_le_div_of_nonneg_left ht.le h (by linarith)) (by positivity)

theorem log_term {s a t : ℝ} (hs : 0 < s) (ha : 0 ≤ a)
    (hT : t < 1) :
    Real.log ((1-s*t/(s+a))/(1-t)) ≤ t / (1-t) * (a / (s+a)) := by
  have h : 0 < 1-t := sub_pos.mpr hT
  have h' : 0 < 1-s*t/(s+a) := by
    rw [sub_pos, div_lt_one (by positivity : 0 < s+a)]
    nlinarith
  apply le_trans (Real.log_le_sub_one_of_pos (by positivity))
  apply le_of_eq
  field_simp
  ring

/-- With the matched-mean comparison as input, only the mean and variance
    estimates for the random number of additions are needed. -/
theorem row_average {I : Type} [Fintype I] (w a D : I → ℝ) {s t r : ℝ}
    (hs : 0 < s) (ht : 0 < t) (hT : t < 1) (hr : 0 ≤ r)
    (hw : ∀ i, 0 ≤ w i) (ha : ∀ i, 0 ≤ a i)
    (mean : ∑ i, w i * a i = r*s)
    (var : ∑ i, w i * (a i-r*s)^2 ≤ r*s)
    (bound : ∀ i, D i ≤ Real.log ((1-s*t/(s+a i))/(1-t)) +
        (s+a i) * kl (s*t/(s+a i)) (t/(1+r))) :
    ∑ i, w i * D i ≤ 2*t*r/(1-t) := by
  have h : 0 < 1-t := sub_pos.mpr hT
  have point (i : I) :
      w i * D i ≤ t/(1-t)/s * (w i * a i + w i * (a i-r*s)^2) := by
    have ai := ha i
    have hd := (bound i).trans (add_le_add
      (log_term hs ai hT) (mismatch hs ai hr ht hT))
    rw [← mul_add, ← add_div] at hd
    have hc := hd.trans (mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_left (by positivity) hs (by linarith)) (by positivity))
    apply le_trans (mul_le_mul_of_nonneg_left hc (hw i))
    apply le_of_eq
    ring
  apply le_trans (sum_le_sum fun i _ => point i)
  rw [← mul_sum, sum_add_distrib, mean]
  apply le_trans (mul_le_mul_of_nonneg_left (add_le_add (le_refl (r*s)) var) (by positivity))
  apply le_of_eq
  field_simp
  ring

#print axioms kl_chi
#print axioms mismatch
#print axioms log_term
#print axioms row_average

end PrecisionRow
