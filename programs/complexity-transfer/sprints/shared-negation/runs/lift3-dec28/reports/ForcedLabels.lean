import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Quotient.Basic

namespace LiftThree.ForcedLabels

open LinearMap Module

variable {K X Y V : Type} [Field K]
  [AddCommGroup X] [Module K X] [AddCommGroup Y] [Module K Y]
  [AddCommGroup V] [Module K V]

/-- Images of the relations satisfied by the reference labels. -/
def defect (A : X →ₗ[K] V) (C : X →ₗ[K] Y) : Submodule K V :=
  (ker C).map A

variable (A : X →ₗ[K] V) (C : X →ₗ[K] Y) (R : Y →ₗ[K] X)

theorem kills (f : V →ₗ[K] K) (z : Y →ₗ[K] K)
    (obs : ∀ x, f (A x) = z (C x)) : defect A C ≤ ker f := by
  rintro _ ⟨x, hx, rfl⟩
  change C x = 0 at hx
  change f (A x) = 0
  rw [obs, hx, map_zero]

/-- The quotient has an explicit matrix of canonical labels. -/
theorem factor (sectionEq : ∀ y, C (R y) = y) (x : X) :
    (defect A C).mkQ (A x) = (defect A C).mkQ (A (R (C x))) := by
  apply sub_eq_zero.mp
  rw [← map_sub, ← map_sub, ← LinearMap.mem_ker, Submodule.ker_mkQ]
  exact ⟨x - R (C x), show C (x - R (C x)) = 0 by
    rw [map_sub, sectionEq, sub_self], rfl⟩

/-- If a direction is lost in the quotient, every observed word kills it. -/
theorem lost (sectionEq : ∀ y, C (R y) = y)
    (f : V →ₗ[K] K) (z : Y →ₗ[K] K) (obs : ∀ x, f (A x) = z (C x))
    (y : Y) (hy : (defect A C).mkQ (A (R y)) = 0) : z y = 0 := by
  rw [← sectionEq y, ← obs]
  apply kills A C f z obs
  have h : A (R y) ∈ ker (defect A C).mkQ := hy
  rwa [Submodule.ker_mkQ] at h

/-- Rank accounting for any surjection with this kernel. -/
theorem cost {W : Type} [AddCommGroup W] [Module K W]
    [FiniteDimensional K V] (π : V →ₗ[K] W)
    (kernel : ker π = defect A C) (onto : Function.Surjective π) :
    finrank K W + finrank K (defect A C) = finrank K V := by
  have eq := π.finrank_range_add_finrank_ker
  rw [range_eq_top.mpr onto, finrank_top, kernel] at eq
  exact eq

#print axioms kills
#print axioms factor
#print axioms lost
#print axioms cost
end LiftThree.ForcedLabels
