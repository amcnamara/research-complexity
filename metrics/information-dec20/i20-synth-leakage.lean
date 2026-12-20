import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace LeakFields

/-- Majorant for the nonconstant part of an inverse partition ratio. -/
theorem inverse (u d : ℝ) (hu : 0 ≤ u) (hud : u ≤ d) (hd : d ≤ 1/2) :
    u / (1-u) ≤ 2*d := by
  rw [div_le_iff₀ (by linarith : 0 < 1-u)]
  nlinarith

/-- One signed cylinder term, simulated by drawing a uniform assignment.
p bounds the magnitude of the function and k counts assignments. -/
theorem cylinder (k p f : ℝ) (hk : 0 ≤ k) (hp : 0 < p) (lo : -p ≤ f) (hi : f ≤ p) :
    0 ≤ k*(1+f/p) ∧ p*(1+f/p) = p+f ∧
    p*k*(1+f/p)^2 ≤ 4*k*p := by
  have a : 0 ≤ 1+f/p := by
    have : -1 ≤ f/p := (le_div_iff₀ hp).mpr (by linarith)
    linarith
  have b : 1+f/p ≤ 2 := by
    have : f/p ≤ 1 := (div_le_iff₀ hp).mpr (by linarith)
    linarith
  refine ⟨mul_nonneg hk a, ?_, ?_⟩
  · field_simp
  · have h : (1+f/p)^2 ≤ 4 := by nlinarith
    linarith only [mul_le_mul_of_nonneg_left h (mul_nonneg hp.le hk)]

/-- Square of the shifted standard Gaussian density divided by a broader
proposal. The quadratic in the integration variable is a translated square. -/
theorem gaussian (s z a : ℝ) (hs : 0 ≤ s) :
    -(z-a)^2+z^2/(2*(1+s)) =
    a^2/(1+2*s) - (1+2*s)/(2*(1+s))*(z-2*(1+s)*a/(1+2*s))^2 := by
  have h : 0 < 1+s := by linarith
  have h' : 0 < 1+2*s := by linarith
  field_simp
  ring

#print axioms inverse
#print axioms cylinder
#print axioms gaussian
end LeakFields
