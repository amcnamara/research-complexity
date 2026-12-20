import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SelectedInteraction

/-- Conditional on a fixed Bob sign, send Alice's source sign through a
channel of signed attenuation w. x and y stand for the requested signs. -/
theorem attenuate (x y t w : ℝ) :
    (1+t*y)/2*((1+x*w)/2) + (1-t*y)/2*((1-x*w)/2)
    = (1+x*y*t*w)/2 := by ring

/-- The alternating increment for a single latent rectangle entry. -/
theorem rectangle (x y z u C b : ℝ) (hc : C ≠ 0) (hb : b ≠ 0) :
    b/4 * (1+x*y*(z*C)*(4*u/(b*C))) = b/4 + x*y*z*u := by
  simp only [div_eq_mul_inv, mul_inv_rev]
  have A : C * C⁻¹ = 1 := mul_inv_cancel₀ hc
  have B : b * b⁻¹ = 1 := mul_inv_cancel₀ hb
  calc
    _ = b/4 + x*y*z*u*(C*C⁻¹)*(b*b⁻¹) := by ring
    _ = _ := by rw [A, B]; ring

/-- Conditional on the selecting word, moving one site in the
second-moment recursion costs only its squared scale. -/
theorem twoSigns (v t : ℝ) :
    ((1+t*v)^2+(1-t*v)^2)/2 = 1+t^2*v^2 := by ring

/-- The block selector can choose either sign, including at a tie. -/
theorem choose (s : ℝ) :
    (if 0 ≤ s then (1:ℝ) else -1) * s = |s| := by
  split
  · rename_i hs
    rw [abs_of_nonneg hs, one_mul]
  · rename_i hs
    rw [abs_of_neg (lt_of_not_ge hs)]
    ring

#print axioms attenuate
#print axioms rectangle
#print axioms twoSigns
#print axioms choose
end SelectedInteraction
