import Mathlib.Analysis.Complex.Hadamard
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
open Complex Complex.HadamardThreeLines

noncomputable section
namespace OrderReview
open Finset
variable {ι : Type*} [Fintype ι]

def barrier (w d : ι → ℝ) (z : ℂ) :=
  ∑ i, (w i : ℂ) * ((1-z) - Complex.sinh ((1-z)*d i) / (Real.sinh (d i) : ℂ))

lemma real_sinh (z : ℂ) :
    (Complex.sinh z).re = Real.sinh z.re * Real.cos z.im := by
  rw [Complex.sinh, Real.sinh_eq]
  simp [Complex.exp_re]
  ring

lemma part (w d : ι → ℝ) (z : ℂ) :
    (barrier w d z).re =
    ∑ i, w i * ((1-z.re) - Real.sinh ((1-z.re)*d i) *
        Real.cos (z.im*d i) / Real.sinh (d i)) := by
  unfold barrier
  rw [Complex.re_sum]
  simp [-Complex.ofReal_sinh, Complex.mul_re, Complex.mul_im, real_sinh, Complex.div_ofReal_re]

lemma half (d : ℝ) (hd : 0 < d) :
    Real.sinh (d/2) / Real.sinh d = 1 / (2 * Real.cosh (d/2)) := by
  have a := Real.sinh_pos_iff.mpr hd
  have b := Real.cosh_pos (d/2)
  have h := Real.sinh_two_mul (d/2)
  rw [mul_div_cancel₀ d (two_ne_zero' ℝ)] at h
  field_simp
  linarith

lemma bound (w d : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hd : ∀ i, 0 < d i)
    (z : ℂ) (hz : z ∈ verticalClosedStrip 0 1) :
    (barrier w d z).re ≤ ∑ i, w i * 2 := by
  change 0 ≤ z.re ∧ z.re ≤ 1 at hz
  rw [part]
  refine sum_le_sum fun i _ => mul_le_mul_of_nonneg_left ?_ (hw i)
  have h := Real.sinh_pos_iff.mpr (hd i)
  have m := Real.sinh_nonneg_iff.mpr (mul_nonneg (sub_nonneg.mpr hz.2) (hd i).le)
  have q := Real.sinh_le_sinh.mpr (mul_le_of_le_one_left (hd i).le
    (show 1-z.re ≤ 1 by linarith [hz.1]))
  have c := mul_le_mul_of_nonneg_left (Real.neg_one_le_cos (z.im*d i)) m
  have r := (le_div_iff₀ h).mpr (show -1*Real.sinh (d i) ≤
    Real.sinh ((1-z.re)*d i)*Real.cos (z.im*d i) by linarith)
  linarith [hz.1]

theorem strip (w d : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hd : ∀ i, 0 < d i)
    (A : ℂ → ℂ) (da : Differentiable ℂ A)
    (ha : ∀ z ∈ verticalClosedStrip 0 1, ‖A z‖ ≤ 1)
    (left : ∀ z : ℂ, z.re = 0 → ‖A z‖ ≤
      Real.exp (-(∑ i, w i * (1 - Real.cos (z.im*d i))))) :
    ‖A (1/2)‖ ≤ Real.exp (-(∑ i, w i * (1 - 1/Real.cosh (d i/2))/2)) := by
  let f (z : ℂ) := A z * Complex.exp (barrier w d z)
  have df : Differentiable ℂ f := by
    apply da.mul
    apply Differentiable.cexp
    unfold barrier
    fun_prop
  have norm (z : ℂ) : ‖f z‖ = ‖A z‖ * Real.exp (barrier w d z).re := by
    rw [show f z = _ from rfl, norm_mul, Complex.norm_exp]
  have hB : BddAbove ((Norm.norm ∘ f) '' verticalClosedStrip 0 1) := by
    use Real.exp (∑ i, w i * 2)
    rintro _ ⟨z,hz,rfl⟩
    rw [Function.comp_apply, norm]
    exact le_trans (mul_le_of_le_one_left (Real.exp_pos _).le (ha z hz))
      (Real.exp_le_exp.mpr (bound w d hw hd z hz))
  have l (z : ℂ) (hz : z.re = 0) : ‖f z‖ ≤ 1 := by
    rw [norm]
    apply le_trans (mul_le_mul_of_nonneg_right (left z hz) (Real.exp_pos _).le)
    rw [← Real.exp_add, part]
    simp [hz, hd, Real.sinh_pos_iff, mul_comm, (Real.sinh_pos_iff.mpr (hd _)).ne']
  have r (z : ℂ) (hz : z.re = 1) : ‖f z‖ ≤ 1 := by
    rw [norm, part]
    simpa [hz] using ha z (by change 0 ≤ z.re ∧ z.re ≤ 1; simp [hz])
  have hz : (1/2 : ℂ) ∈ verticalClosedStrip 0 1 := by
    change 0 ≤ (1/2 : ℂ).re ∧ (1/2 : ℂ).re ≤ 1
    norm_num
  have est := norm_le_interp_of_mem_verticalClosedStrip₀₁' f hz
    df.diffContOnCl hB l r
  rw [norm, Real.one_rpow, Real.one_rpow, one_mul] at est
  have val : (barrier w d (1/2)).re =
      ∑ i, w i * (1 - 1/Real.cosh (d i/2))/2 := by
    rw [part]
    refine sum_congr rfl fun i _ => ?_
    norm_num
    rw [show (1/2:ℝ)*d i = d i/2 by ring, half _ (hd i)]
    ring
  rw [val] at est
  rw [Real.exp_neg, ← one_div, le_div_iff₀ (Real.exp_pos _)]
  exact est

#print axioms strip
end OrderReview
