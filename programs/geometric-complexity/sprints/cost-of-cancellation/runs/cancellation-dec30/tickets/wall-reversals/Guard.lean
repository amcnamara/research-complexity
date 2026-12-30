import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WallReversals

/-- b' is the marked matching value. The guard R+C covers any discrepancy. -/
theorem guarded (R C b b' : ℝ) (hle : b ≤ b') (heq : C ≤ 0 → b' = b) :
    max (max 0 (R + b - b')) (R + C) = max 0 (R + max 0 C) := by
  rcases le_total C 0 with h | h
  · rw [heq h, add_sub_cancel_right, max_eq_left h, add_zero]
    exact max_eq_left (by linarith [le_max_right (0:ℝ) R])
  · rw [max_assoc, max_eq_right (show R + b - b' ≤ R + C by linarith),
      max_eq_right h]

/-- In the interior of the endpoint wall the pivot ties while its guard loses. -/
theorem pivot (R C b b' : ℝ) (hR : R = 0) (hC : C < 0)
    (heq : C ≤ 0 → b' = b) :
    R + b - b' = 0 ∧ R + C < 0 := by
  rw [heq hC.le, hR]
  simp [hC]

/-- Inject a perturbation into the physical high node. Its low wire uses
the same node with sign minus. Both signed paths reach different ranks. -/
theorem injected (a b H S δ : ℝ) :
    (a * (H + δ) + b * (S - (H + δ))) - (a * H + b * (S - H)) =
    (a - b) * δ := by ring

theorem influence (a b H S δ : ℝ) (hab : a ≠ b) (hd : δ ≠ 0) :
    (a * (H + δ) + b * (S - (H + δ))) ≠ (a * H + b * (S - H)) := by
  apply sub_ne_zero.mp
  rw [injected]
  exact mul_ne_zero (sub_ne_zero.mpr hab) hd

#print axioms guarded
#print axioms pivot
#print axioms injected
#print axioms influence
end WallReversals
