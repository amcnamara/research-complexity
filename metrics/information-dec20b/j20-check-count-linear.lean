import Mathlib.Analysis.Complex.Hadamard
import Mathlib.Tactic.Linarith

open Complex Complex.HadamardThreeLines
namespace CountLinearCheck

/-- Interpolate one scalar correlation, after summing over active sections.
The right endpoint argument yields a fourth root, before this step. -/
theorem transfer (G : ℂ → ℂ) (dG : Differentiable ℂ G) (a τ m : ℝ)
    (ha : 0 ≤ a) (ht : 0 ≤ τ) (ht' : τ ≤ 1/2)
    (hall : ∀ z ∈ verticalClosedStrip 0 1, ‖G z‖ ≤ 1)
    (hr : ∀ z : ℂ, z.re = 1 → ‖G z‖ ≤ a ^ (m/4)) :
    ‖G ((2*τ : ℝ) : ℂ)‖ ≤ a ^ (m*τ/2) := by
  have hb : BddAbove ((Norm.norm ∘ G) '' verticalClosedStrip 0 1) := by
    use 1
    rintro _ ⟨z,hz,rfl⟩
    exact hall z hz
  have h0 (z : ℂ) (hz : z.re = 0) : ‖G z‖ ≤ 1 :=
    hall z (by change 0 ≤ z.re ∧ z.re ≤ 1; simp [hz])
  have hz : ((2*τ : ℝ) : ℂ) ∈ verticalClosedStrip 0 1 := by
    change 0 ≤ ((2*τ : ℝ) : ℂ).re ∧ ((2*τ : ℝ) : ℂ).re ≤ 1
    simp only [ofReal_re]
    constructor <;> linarith
  have h := norm_le_interp_of_mem_verticalClosedStrip'
    zero_lt_one hz dG.diffContOnCl hb h0 hr
  simp only [Real.one_rpow, one_mul, ofReal_re, sub_zero, div_one] at h
  rw [← Real.rpow_mul ha, show m/4*(2*τ) = m*τ/2 by ring] at h
  exact h

/-- One disagreement pair leaves two orthogonal rows of equal mass. -/
theorem row (a b : ℝ) :
    ((a+b)/2)^2 + ((a-b)/2)^2 = (a^2+b^2)/2 := by ring

#print axioms transfer
#print axioms row
end CountLinearCheck
