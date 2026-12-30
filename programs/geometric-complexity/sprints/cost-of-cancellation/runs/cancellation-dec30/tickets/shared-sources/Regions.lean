import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SharedSources
open Finset

noncomputable def clip (x t : ℝ) : ℝ := max (-t) (min x t)

/-- Guarded selection. At radius zero only the exterior value matters. -/
theorem guarded (a b y t : ℝ) (pos : 0 ≤ t)
    (zero : t = 0 → a = y)
    (on : 0 < t → b = y ∧ |y-a| < t) :
    a + clip (b-a) t = y := by
  rcases pos.eq_or_lt with eq | lt
  · rw [← eq, zero eq.symm]
    simp [clip]
  · obtain ⟨rfl,h⟩ := on lt
    rw [clip, min_eq_left (abs_lt.mp h).2.le, max_eq_right (abs_lt.mp h).1.le]
    linarith

/-- No arbitrary replacement for the active branch can be hidden by clipping
when the target is in the interior. -/
theorem essential (a b y t : ℝ) (strict : |y-a| < t)
    (correct : a + clip (b-a) t = y) : b = y := by
  obtain ⟨lo,hi⟩ := abs_lt.mp strict
  unfold clip at correct
  rcases le_total t (b-a) with h | h
  · rw [min_eq_right h, max_eq_right (by linarith)] at correct
    linarith
  rw [min_eq_left h] at correct
  rcases le_total (b-a) (-t) with h' | h'
  · rw [max_eq_left h'] at correct
    linarith
  rw [max_eq_right h'] at correct
  linarith

/-- A bound on generators survives every nonnegative linear combination,
including directions in the zero set of the guard. -/
theorem coneBound {I : Type} (v : Finset I) (p z w : I → ℝ) (K : ℝ)
    (nn : ∀ i ∈ v, 0 ≤ w i) (ratios : ∀ i ∈ v, |z i| ≤ K * p i) :
    |∑ i ∈ v, w i * z i| ≤ K * ∑ i ∈ v, w i * p i := by
  apply (abs_sum_le_sum_abs _ _).trans
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  rw [abs_mul, abs_of_nonneg (nn i hi), mul_left_comm K]
  exact mul_le_mul_of_nonneg_left (ratios i hi) (nn i hi)

#print axioms guarded
#print axioms essential
#print axioms coneBound
end SharedSources
