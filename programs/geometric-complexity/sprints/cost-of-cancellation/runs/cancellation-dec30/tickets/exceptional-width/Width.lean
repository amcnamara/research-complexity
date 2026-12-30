import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ExceptionalWidth
open Finset Module

/-- A signed column change with linear residual price response.
The alternating comparison uses two inside pairs and two cross pairs. -/
theorem inside {O : Type*} [Fintype O] (p x : ℝ) (a c z : O → ℝ)
    (tight : ∀ j, c j * z j = 0)
    (eq : ∑ j, 2*(a j-c j)*z j = -((-4-2*p)*x)) :
    ∑ j, a j * z j = (2+p)*x := by
  have h (j : O) : 2*(a j-c j)*z j = 2*(a j*z j) := by
    rw [mul_assoc, sub_mul, tight, sub_zero]
  simp_rw [h, ← mul_sum] at eq
  linarith

/-- Axis steps in the parameter box separate the live distances. -/
theorem live {I O : Type*} [Fintype I] [Fintype O] [DecidableEq I]
    (a : I → O → ℝ) (z : I → O → ℝ) (d : I → ℝ)
    (nz : ∀ i, d i ≠ 0)
    (sep : ∀ i k, ∑ j, a k j * z i j = if i = k then d i else 0) :
    Fintype.card I ≤ Fintype.card O := by
  classical
  have ind : LinearIndependent ℝ a := by
    rw [Fintype.linearIndependent_iff]
    intro w hw i
    have hh : ∑ k, w k * (∑ j, a k j * z i j) = 0 := by
      simp_rw [mul_sum, ← mul_assoc]
      rw [sum_comm]
      refine sum_eq_zero fun j _ => ?_
      rw [← sum_mul]
      have entry := congrFun hw j
      simp only [sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at entry
      rw [entry, zero_mul]
    simp_rw [sep i, mul_ite, mul_zero] at hh
    simp only [sum_ite_eq, mem_univ, if_true] at hh
    exact (mul_eq_zero.mp hh).resolve_right (nz i)
  simpa only [finrank_pi] using ind.fintype_card_le_finrank

/-- The change in slack on the two successive reference prefixes. -/
theorem readRank (a r : ℝ) :
    -(2*(a+1)*(a+1) - (a+1)^2 - (2*r-1) - (2*a*a - a^2)) =
      2*(r-(a+1)) := by ring

/-- Each support class may use a different list of pivot coordinates. -/
theorem supportCode {P E I : Type*} [Fintype P] [Fintype E] [Fintype I]
    {m : ℕ} (s : P → E → Bool) (pivot : (E → Bool) → P → I → Fin m)
    (separate : ∀ p q, s p = s q → pivot (s p) p = pivot (s p) q → p = q) :
    Fintype.card P ≤ 2 ^ Fintype.card E * m ^ Fintype.card I := by
  classical
  let code := fun p => (s p, pivot (s p) p)
  have inj : Function.Injective code := by
    intro p q eq
    have he : s p = s q := congrArg Prod.fst eq
    have hc : pivot (s p) p = pivot (s q) q := congrArg Prod.snd eq
    rw [← he] at hc
    exact separate p q he hc
  simpa using Fintype.card_le_of_injective code inj

#print axioms inside
#print axioms live
#print axioms readRank
#print axioms supportCode
end ExceptionalWidth
