import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Local checks of the reversed cone in outer.md. -/
namespace ReversedGrid
open Finset

/-- A genuine binary string contradicts its own shifted equation at
    the last positive scale, also when signed fields cancel. -/
theorem rejectOwn {I : Type*} [Fintype I] (bits : I → Bool) (z : I → ℝ)
    {s e v : ℝ} (hs : 0 < s) (he : 0 < e) (hv : 0 ≤ v)
    (exactBits : ∀ i, z i = if bits i then s else 0)
    (eqn : v = (∑ i, if bits i then s - z i else z i) - e*s) : False := by
  have hz : ∀ i, (if bits i then s - z i else z i) = 0 := by
    intro i
    rw [exactBits i]
    cases bits i <;> simp
  simp_rw [hz] at eqn
  rw [sum_const_zero] at eqn
  linarith [mul_pos he hs]

/-- A nonzero feasible point cannot have zero deficit at an open winner. -/
theorem strictGap {Y : Type*} (K : Y → Prop) (y : Y) (t h score : ℝ)
    (epi : h ≤ t) (support : score ≤ h)
    (openWinner : score = h → K y) (exclude : K y → t ≠ h) : 0 < t - score := by
  by_contra bad
  have win : score = h := by linarith
  exact exclude (openWinner win) (by linarith)

/-- On the projected cone the same positive fraction can be subtracted
    on all nonnegative combinations of the checked generators. -/
theorem extendMargin {I : Type*} [Fintype I] (a gap scale : I → ℝ) (mu : ℝ)
    (valid : ∀ i, mu * scale i ≤ gap i) (pos : ∀ i, 0 ≤ a i) :
    0 ≤ (∑ i, a i * gap i) - mu * (∑ i, a i * scale i) := by
  apply sub_nonneg.mpr
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (valid i) (pos i)

/-- After arbitrary facet scaling only the restored part depends on the
    prescribed row weights. It is one nonnegative row times the ones vector. -/
theorem restore (A mu scale eta r : ℝ) (h : eta*r ≤ mu*scale) :
    0 ≤ mu*scale-eta*r ∧
    (A-mu*scale)+(mu*scale-eta*r) = A-eta*r := by
  constructor <;> linarith

#print axioms rejectOwn
#print axioms strictGap
#print axioms extendMargin
#print axioms restore
end ReversedGrid
