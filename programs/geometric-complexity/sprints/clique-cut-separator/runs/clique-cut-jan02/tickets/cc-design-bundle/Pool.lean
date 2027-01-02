import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! No individual conditional pairs are used. The reveal mixture only
    bounds the singleton reading at a designated cut. -/
namespace RarePool
open Finset

/-- Every pooled state pays at least its mixture on the hit options
    up to the dominant-pattern and singleton approximation errors. -/
theorem hitCharge {I : Type*} [Fintype I] (p hit row : I → ℝ)
    (eps tolerance mean internal : ℝ)
    (mass : ∑ i, p i = 1)
    (pos : ∀ i, 0 ≤ p i)
    (bound : ∀ i, row i ≤ 1-hit i + eps)
    (estimate : mean ≤ (∑ i, p i * row i) + tolerance)
    (pairs : 0 ≤ internal) :
    (∑ i, p i * hit i) - eps - tolerance ≤ 1-mean+internal := by
  have h : ∑ i, p i * row i ≤ ∑ i, (p i - p i * hit i + p i * eps) := by
    apply sum_le_sum
    intro i _
    have b := mul_le_mul_of_nonneg_left (bound i) (pos i)
    linarith
  rw [sum_add_distrib, sum_sub_distrib, ← sum_mul, mass] at h
  linarith

/-- The total charged exposure hitting the cut is bounded even when
    the weights of the pooled states are selected per cut. -/
theorem exposure {J : Type*} [Fintype J] (w paid loss : J → ℝ)
    (error eta : ℝ) (pos : ∀ j, 0 ≤ w j)
    (bill : ∀ j, paid j - error ≤ loss j)
    (parent : ∑ j, w j * loss j ≤ eta) :
    ∑ j, w j * paid j ≤ eta + (∑ j, w j)*error := by
  have h : ∑ j, w j * paid j - (∑ j, w j)*error ≤ ∑ j, w j * loss j := by
    rw [sum_mul, ← sum_sub_distrib]
    apply sum_le_sum
    intro j _
    rw [← mul_sub]
    exact mul_le_mul_of_nonneg_left (bill j) (pos j)
  linarith

/-- Every fixed object can be shared by many histories, but its entire
    admitted set of tied choices has bounded mass under one test law. -/
theorem covering {I J : Type*} [Fintype I] [Fintype J]
    (pay : I → J → ℝ) (need : I → ℝ) (cap : ℝ)
    (cover : ∀ i, need i ≤ ∑ j, pay i j)
    (per : ∀ j, ∑ i, pay i j ≤ cap) :
    ∑ i, need i ≤ Fintype.card J * cap := by
  calc
    ∑ i, need i ≤ ∑ i, ∑ j, pay i j := sum_le_sum fun i _ => cover i
    _ = ∑ j, ∑ i, pay i j := sum_comm
    _ ≤ ∑ _j : J, cap := sum_le_sum fun j _ => per j
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]

/-- A positive coefficient in a nonnegative lower bound at a tie
    cannot purchase a strictly positive loss. -/
theorem zeroTerm {I : Type*} [Fintype I] [DecidableEq I]
    (w f : I → ℝ) (pos : ∀ i, 0 ≤ w i) (safe : ∀ i, 0 ≤ f i)
    (tie : ∑ i, w i * f i ≤ 0) (i : I) (active : 0 < w i) :
    f i = 0 := by
  have h := single_le_sum (f := fun j => w j * f j)
    (fun j _ => mul_nonneg (pos j) (safe j)) (mem_univ i)
  have small : w i * f i ≤ 0 := h.trans tie
  have zero : w i * f i = 0 := le_antisymm small (mul_nonneg (pos i) (safe i))
  exact (mul_eq_zero.mp zero).resolve_left active.ne'

#print axioms hitCharge
#print axioms exposure
#print axioms covering
#print axioms zeroTerm
end RarePool
