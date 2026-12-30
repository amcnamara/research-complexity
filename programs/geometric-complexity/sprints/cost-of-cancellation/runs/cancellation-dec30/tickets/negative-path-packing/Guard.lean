import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local identities for the obstruction to counting nonzero transmissions. -/
namespace TerminalGuard

/-- The two residuals are identically zero and the last max exactly offsets
    the subtracted half hinge, including at zero. -/
theorem values (z : ℝ) :
    let r := max z 0
    let u := max (-r) 0
    let v := max (z-r) 0
    u = 0 ∧ v = 0 ∧ max (-u) (z/2-v) = r/2 := by
  dsimp
  have hu : max (-(max z 0)) 0 = 0 := max_eq_right (neg_nonpos.mpr (le_max_right _ _))
  have hv : max (z - max z 0) 0 = 0 := max_eq_right (sub_nonpos.mpr (le_max_left _ _))
  rw [hu, hv, neg_zero, sub_zero]
  rcases le_total z 0 with h | h
  · rw [max_eq_right h, max_eq_left (show z/2 ≤ 0 by linarith)]
    simp
  · rw [max_eq_left h, max_eq_right (show 0 ≤ z/2 by linarith)]
    simp

/-- Increments from the guard before and after propagating through the
    original fraction s. The last equation is the selected gap response
    to any perturbation dz arriving through the parents of the old max. -/
theorem transport (s K dz : ℝ) (binary : s = 0 ∨ s = 1) :
    let du := -K*(1-s)
    let dv := -K*s
    let dr := -K/2 - (1-s)*du - s*dv
    let direct := K*s/2 + s*dv
    dr = K/2 ∧ direct + s*dr = 0 ∧
      (1-s)*(-(s*dz)) + s*(dz-s*dz) = 0 := by
  rcases binary with h | h <;> subst s <;> dsimp <;> constructor
  all_goals first | ring1 | (constructor <;> ring1)

#print axioms values
#print axioms transport
end TerminalGuard
