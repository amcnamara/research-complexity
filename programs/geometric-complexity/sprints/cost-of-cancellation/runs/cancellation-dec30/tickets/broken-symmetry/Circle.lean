import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace BrokenSymmetry
open Finset Module

/-- After subtracting the edge mean of a regular array, both edge
arrays have zero incident sums. Conditional averages over the chosen
edge, the two stars and the disjoint edges give this scalar. -/
theorem edgeAverage (s a z : ℝ) (h₂ : s - 2 ≠ 0) (h₃ : s - 3 ≠ 0) :
    a*z + 2*((-a)*(-z)/(s-2)) + a*z/((s-2)*(s-3)/2) = (s-1)/(s-3)*(a*z) := by
  field_simp
  ring

/-- The centered equation on a live cell, after termwise tightness. -/
theorem readMean {O : Type*} [Fintype O] (q x : ℝ)
    (a u z : O → ℝ) (tight : ∀ o, a o * z o = 0)
    (eq : q*x + ∑ o, (a o - u o)*z o = 0) :
    ∑ o, u o * z o = q*x := by
  simp_rw [sub_mul, tight, zero_sub, sum_neg_distrib] at eq
  exact (sub_eq_zero.mp (by rw [sub_eq_add_neg]; exact eq)).symm

/-- Each selected distance reads a different independent change of
price through the same vector of orbit means. -/
theorem distanceCost {I O : Type*} [Fintype I] [Fintype O]
    (m : I → O → ℝ) (z : I → O → ℝ)
    (hit : ∀ i, ∑ o, m i o * z i o ≠ 0)
    (off : ∀ i j, i ≠ j → ∑ o, m j o * z i o = 0) :
    Fintype.card I ≤ Fintype.card O := by
  classical
  have ind : LinearIndependent ℝ m := by
    rw [Fintype.linearIndependent_iff]
    intro w hw i
    have h : ∑ j, w j * (∑ o, m j o * z i o) = 0 := by
      simp_rw [mul_sum, ← mul_assoc]
      rw [sum_comm]
      refine sum_eq_zero fun o _ => ?_
      rw [← sum_mul]
      have entry := congrFun hw o
      simp only [sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at entry
      rw [entry, zero_mul]
    rw [sum_eq_single i] at h
    · exact (mul_eq_zero.mp h).resolve_right (hit i)
    · intro j _ ne
      rw [off i j (Ne.symm ne), mul_zero]
    · simp
  simpa only [finrank_pi] using ind.fintype_card_le_finrank

#print axioms edgeAverage
#print axioms readMean
#print axioms distanceCost

end BrokenSymmetry
