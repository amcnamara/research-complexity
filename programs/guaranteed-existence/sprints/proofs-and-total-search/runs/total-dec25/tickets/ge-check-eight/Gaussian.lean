import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.MeasureTheory.Group.Integral
import Mathlib.Tactic

/-! The loss from pairing one mean-square hole factor with one
mean-square auxiliary factor. The Gaussian majorant integrates to a
constant independent of the shift. -/

namespace Window
open MeasureTheory Real

/-- x is the mean row sign, p the number of hole slots and l the
number of all slots. t is the displacement in the row center. -/
theorem energy (l p r δ x t : ℝ) (hr : l*r = p) (hd : p*δ = l-p) :
    let b := r*(x-δ)-t
    p*(1-2*b*x+b^2)+(l-p)*(1+b)^2 = l-p*r*(x-δ)^2+l*t^2 := by
  dsimp
  rw [← hr] at hd ⊢
  linear_combination -2*(r*(x-δ)-t)*hd

/-- Take s pairs. The correction (H-1)(V-1) is negative to second
order if H and V deviate in opposite directions. -/
theorem paired {p h s H V : ℝ} (hs : 0 ≤ s) (hp : s ≤ p) (hh : s ≤ h)
    (hH : 0 < H) (hV : 0 < V) :
    p*log H + h*log V ≤ p*(H-1) + h*(V-1) + s*((H-1)*(V-1)) := by
  have h1 := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos hH) (sub_nonneg.mpr hp)
  have h2 := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos hV) (sub_nonneg.mpr hh)
  have h3 := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (mul_pos hH hV)) hs
  rw [log_mul hH.ne' hV.ne'] at h3
  linarith only [h1, h2, h3]

/-- The second moment used with pair switching only needs fourth powers
whose excess sum is logarithmic. -/
theorem fourth {b z : ℝ} (hb : |b| ≤ 1) (hz : |z| = 1) :
    (z-b)^4-1 ≤ 2*((z-b)^2-1) + 9*b^2 := by
  have hsq : z^2 = 1 := by rw [← sq_abs z, hz, one_pow]
  have hi : |b-2*z| ≤ 3 := (abs_sub _ _).trans (by rw [abs_mul, hz]; norm_num; linarith)
  have hk : (b-2*z)^2 ≤ 9 := by
    rw [← sq_abs]
    exact (pow_le_pow_left₀ (abs_nonneg _) hi 2).trans (by norm_num)
  have he : (z-b)^2-1 = b*(b-2*z) := by linarith only [hsq]
  have ha := mul_le_mul_of_nonneg_left hk (sq_nonneg b)
  rw [← mul_pow, ← he] at ha
  linarith only [ha]

noncomputable def density (u : ℝ) := exp (-(u^2)/6) / √(6*π)

/-- Integrate the pointwise majorant on the whole real line.
No limiting exchange is involved and v is unrestricted. -/
theorem gaussian (v ε : ℝ) :
    (∫ u : ℝ, density u * exp ((u^2-v^2)/2-(v-u)^2+ε)) = exp ε / 2 := by
  have prod (u : ℝ) :
      density u * exp ((u^2-v^2)/2-(v-u)^2+ε) =
        (exp ε / √(6*π)) * exp (-(2/3 : ℝ) * (u-3*v/2)^2) := by
    unfold density
    rw [div_mul_eq_mul_div, div_mul_eq_mul_div, ← exp_add, ← exp_add]
    congr 2
    ring
  simp_rw [prod]
  have he : (∫ u : ℝ, exp (-(2/3 : ℝ) * (u-3*v/2)^2)) = √(π / (2/3)) := by
    exact (integral_sub_right_eq_self (fun x : ℝ => exp (-(2/3 : ℝ) * x^2))
      (3*v/2)).trans (integral_gaussian _)
  have hs : √(π / (2/3)) = √(6*π) / 2 := by
    rw [show π / (2/3) = (6*π)/2^2 by ring, sqrt_div (by positivity), sqrt_sq (by norm_num)]
  rw [integral_const_mul, he, hs]
  field_simp

#print axioms energy
#print axioms paired
#print axioms fourth
#print axioms gaussian
end Window
