import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.LinearAlgebra.LinearIndependent.Defs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite real identities for the matching versus odd cut prefix argument. -/
namespace OddPrefix

open Finset

/-- For a crossed bit b and entering prefix parity p, the charge is
    b minus the change in the parity price. -/
theorem localCharge (p b : Bool) (t : ℝ) :
    (if b then 1 - t * (if p then -1 else 1) else 0) =
      (if b then (1 : ℝ) else 0) -
        t * ((if xor p b then 1 else 0) - (if p then 1 else 0)) := by
  cases p <;> cases b <;> simp

variable {I Y : Type*} [Fintype I] [Fintype Y]

/-- Toggling two shore bits gives such a permutation for each
    nonconstant sign and each product of distinct signs. -/
theorem cancel (f : Y → ℝ) (e : Y ≃ Y) (h : ∀ y, f (e y) = - f y) :
    (∑ y, f y) = 0 := by
  have hh := Equiv.sum_comp e f
  simp only [h, Finset.sum_neg_distrib] at hh
  linarith

/-- Extract one coefficient in a relation which can include a constant
    function. No lower bound on the scale is used. -/
theorem extract (w : I → Y → ℝ) (c : I → ℝ) (t a : ℝ) (ht : t ≠ 0) (i : I)
    (hz : (∑ y, w i y) = 0)
    (hn : (∑ y, w i y * w i y) ≠ 0)
    (ho : ∀ j, j ≠ i → (∑ y, w j y * w i y) = 0)
    (rel : ∀ y, a + ∑ j, c j * (1 - t * w j y) = 0) :
    c i = 0 := by
  classical
  have h : ∀ y, (a + ∑ j, c j) * w i y =
      ∑ j, t * c j * (w j y * w i y) := by
    intro y
    specialize rel y
    simp only [mul_sub, mul_one, sum_sub_distrib] at rel
    have eq : a + ∑ j, c j = ∑ j, c j * (t * w j y) := by linarith
    rw [eq, Finset.sum_mul]
    exact sum_congr rfl fun j _ => by ring
  have hh := sum_congr (s₁ := univ) rfl (fun y _ => h y)
  rw [← Finset.mul_sum, hz, mul_zero, Finset.sum_comm] at hh
  simp_rw [← Finset.mul_sum] at hh
  rw [sum_eq_single i] at hh
  · exact (mul_eq_zero.mp ((mul_eq_zero.mp hh.symm).resolve_right hn)).resolve_left ht
  · intro j _ hji
    rw [ho j hji, mul_zero]
  · simp

theorem independent (w : I → Y → ℝ) (t : ℝ) (ht : t ≠ 0)
    (hz : ∀ i, (∑ y, w i y) = 0)
    (hn : ∀ i, (∑ y, w i y * w i y) ≠ 0)
    (ho : ∀ i j, j ≠ i → (∑ y, w j y * w i y) = 0) :
    LinearIndependent ℝ (fun i y => 1 - t * w i y) := by
  apply Fintype.linearIndependent_iff.mpr
  intro c h i
  apply extract w c t 0 ht i (hz i) (hn i) (ho i)
  intro y
  have hw := congrFun h y
  simpa only [zero_add, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] using hw

#print axioms OddPrefix.localCharge
#print axioms OddPrefix.cancel
#print axioms OddPrefix.extract
#print axioms OddPrefix.independent
end OddPrefix
