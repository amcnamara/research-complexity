import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace FiberFeedback
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Scaled posterior equalities at a blank force every pair of map rows
to be different. The scaling is the number of alternative labels. -/
theorem separate (q w : ι → ℝ) (p : ι → ι → ℝ)
    (total : ∑ z, w z = 1) (rows : ∀ i, ∑ z, p i z = 1)
    (posterior : ∀ i z, (1 - q i) * p i z = if i = z then 0 else w z)
    (i j : ι) (ne : i ≠ j) (positive : 0 < q i) (small : q i < 1) :
    w i = q i ∧ p i ≠ p j := by
  have wi : w i = q i := by
    have h : (1 - q i) * (∑ z, p i z) + w i = ∑ z, w z := by
      rw [mul_sum, ← sum_erase_add _ _ (mem_univ i),
        ← sum_erase_add univ w (mem_univ i)]
      have rest : ∑ z ∈ univ.erase i, (1 - q i) * p i z =
          ∑ z ∈ univ.erase i, w z := by
        apply sum_congr rfl
        intro z hz
        rw [posterior, if_neg (mem_erase.mp hz).1.symm]
      rw [rest, posterior, if_pos rfl, add_zero]
    rw [rows, total] at h
    linarith
  refine ⟨wi, ?_⟩
  have a := posterior i i
  rw [if_pos rfl] at a
  have pi0 := (mul_eq_zero.mp a).resolve_left (sub_ne_zero.mpr small.ne')
  have b := posterior j i
  intro eq
  rw [if_neg ne.symm, ← eq, pi0, mul_zero, wi] at b
  exact positive.ne b

#print axioms separate
end FiberFeedback
