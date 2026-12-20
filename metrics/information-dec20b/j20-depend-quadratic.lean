import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace RobustPhase

noncomputable def loss (t : ℝ) := 2 - 2*Real.cos t

/-- The modulus after integration of one unbiased bit. -/
theorem half_angle (t : ℝ) :
    Real.cos (t/2)^2 = 1-loss t/4 := by
  have h := Real.cos_two_mul (t/2)
  rw [show 2*(t/2) = t by ring] at h
  unfold loss
  linarith

/-- Removing a perturbation from the phase at an unchanged letter. -/
theorem drop_error (t r : ℝ) : loss (t-r) ≤ 2*loss t + 2*r^2 := by
  have h : loss (t-r) ≤ 2*loss t + 2*loss r := by
    unfold loss
    rw [Real.cos_sub]
    nlinarith [Real.sin_sq_add_cos_sq t, Real.sin_sq_add_cos_sq r,
      sq_nonneg (Real.sin t + Real.sin r),
      sq_nonneg (Real.cos t + Real.cos r - 2)]
  have hr : loss r ≤ r^2 := by
    have p : Real.sin (r/2)^2 ≤ (r/2)^2 := Real.sin_sq_le_sq
    nlinarith [half_angle r, Real.sin_sq_add_cos_sq (r/2)]
  linarith

/-- The second mask has a positive characteristic function. -/
theorem auxiliary (t : ℝ) :
    let a := 3/4 + Real.cos t/4
    a = 1-loss t/8 ∧ 1/2 ≤ a ∧ a ≤ 1 := by
  dsimp
  unfold loss
  refine ⟨by ring, ?_, ?_⟩
  · linarith [Real.neg_one_le_cos t]
  · linarith [Real.cos_le_one t]

#print axioms half_angle
#print axioms drop_error
#print axioms auxiliary
end RobustPhase
