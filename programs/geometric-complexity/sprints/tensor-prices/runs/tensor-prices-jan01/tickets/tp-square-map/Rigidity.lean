import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic

namespace Readout
open Module

/-- If a diagonal matrix stays diagonal in the second basis, the pattern
of nonzero entries identifies its diagonal on each connected component. -/
theorem commonColumn {ι : Type} (d e : ι → ℝ) (J : ι → ι → ℝ)
    (agree : ∀ i j, d i * J i j = J i j * e j)
    (cover : ∀ i k, ∃ j, J i j ≠ 0 ∧ J k j ≠ 0) (i k : ι) : d i = d k := by
  obtain ⟨j, hi, hk⟩ := cover i k
  have one (l : ι) (h : J l j ≠ 0) : d l = e j := by
    apply mul_right_cancel₀ h
    rw [agree, mul_comm]
  exact (one i hi).trans (one k hk).symm

variable {V : Type} [AddCommGroup V] [Module ℝ V]

/-- Propagate agreement of the two shifts through one more shift. -/
theorem move (U W : V →ₗ[ℝ] V) (c : ℝ)
    (quad : ∀ y, U (U y) = c • U y - y)
    (x : V) (comm : U (W x) = W (U x)) :
    U (W (U x)) = W (U (U x)) := by
  rw [← comm, quad, quad, map_sub, map_smul, comm]

/-- A commutator zero at the double-zero corner vanishes at the other
three corners of a Boolean face, given the two quadratic relations. -/
theorem corners (U W : V →ₗ[ℝ] V) (c d : ℝ)
    (qu : ∀ y, U (U y) = c • U y - y)
    (qw : ∀ y, W (W y) = d • W y - y)
    (x : V) (comm : U (W x) = W (U x)) :
    U (W (U x)) = W (U (U x)) ∧
    U (W (W x)) = W (U (W x)) ∧
    U (W (U (W x))) = W (U (U (W x))) := by
  have second := (move W U d qw x comm.symm).symm
  exact ⟨move U W c qu x comm, second, move U W c qu (W x) second⟩

/-- A linear combination of plane energies is determined by seed
measurements if they determine its values on the entire orbit and the
observations detect all these quadratic forms. -/
theorem seeds {ι β : Type} [Fintype ι] [Fintype β] {X : Type}
    (eval : (ι → ℝ) →ₗ[ℝ] (β → ℝ)) (seed : X → β)
    (detect : ∀ a, (∀ x, eval a (seed x) = 0) → a = 0) :
    Fintype.card ι ≤ Fintype.card β := by
  have inj : Function.Injective eval := by
    intro a b h
    apply sub_eq_zero.mp
    apply detect
    intro x
    rw [map_sub, h, sub_self]
    rfl
  simpa using LinearMap.finrank_le_finrank_of_injective inj

#print axioms commonColumn
#print axioms move
#print axioms corners
#print axioms seeds
end Readout
