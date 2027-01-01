import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace OutputKernels
open Module
variable {K A B C D : Type} [Field K]
variable [AddCommGroup A] [Module K A] [AddCommGroup B] [Module K B]
variable [AddCommGroup C] [Module K C] [AddCommGroup D] [Module K D]

/-- A proposed local substitution larger than the baseline admits a nonzero
input killing every baseline feature. -/
theorem kill [Module.Finite K C] (L : A →ₗ[K] C)
    (h : finrank K C < finrank K A) : ∃ x, x ≠ 0 ∧ L x = 0 := by
  by_contra! no
  have hinj : Function.Injective L := by
    intro x y eq
    by_contra ne
    apply no (x-y) (sub_ne_zero.mpr ne)
    rw [map_sub, eq, sub_self]
  exact (not_lt.mpr (LinearMap.finrank_le_finrank_of_injective hinj)) h

/-- The output cannot be nonsingular on the proposed inputs when its value
vanishes on the product of the two kernels. The spaces are the synthetic
inputs themselves, so neither must contain any observed vector. -/
theorem joint [Module.Finite K C] [Module.Finite K D]
    {V : Type} [Zero V] (f : A → B → V) (L : A →ₗ[K] C) (R : B →ₗ[K] D)
    (zero : ∀ x y, L x = 0 → R y = 0 → f x y = 0)
    (regular : ∀ x y, x ≠ 0 → y ≠ 0 → f x y ≠ 0) :
    finrank K A ≤ finrank K C ∨ finrank K B ≤ finrank K D := by
  by_contra! bad
  obtain ⟨x, hx, hz⟩ := kill L bad.1
  obtain ⟨y, hy, hw⟩ := kill R bad.2
  exact regular x y hx hy (zero x y hz hw)

/-- One killed input in each of three distinct slot pairs
forces every swap orientation to vanish on at least one side. -/
theorem three_slots {E : Type} [Zero E] (a b c : Bool) (x y : E)
    (hx : (a && b || a && c || b && c) = true → x = 0)
    (hy : (!a && !b || !a && !c || !b && !c) = true → y = 0) :
    x = 0 ∨ y = 0 := by
  cases a <;> cases b <;> cases c <;> simp_all

/-- Norm accounting at a complex join in real coordinates. -/
theorem join (a b c d : ℝ) :
    (a*c - b*d)^2 + (a*d + b*c)^2 = (a^2 + b^2)*(c^2+d^2) := by ring

#print axioms kill
#print axioms joint
#print axioms three_slots
#print axioms join
end OutputKernels
