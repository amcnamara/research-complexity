import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/- The row-pair and exit-difference chart has a left inverse by reading
   its pair coordinates and its nonreference exits. Every chart column
   is charged modulo W to the maximal list indexed by I. -/

open Module
namespace Aligned

variable {K V X I : Type} [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] [AddCommGroup X] [Module K X]
    [Fintype I]

theorem budget (W : Submodule K V) (place : X →ₗ[K] V) (read : V →ₗ[K] X)
    (split : ∀ x, read (place x) = x) (H : (I → K) →ₗ[K] V)
    (charge : ∀ x, ∃ c, place x - H c ∈ W) :
    finrank K X ≤ finrank K W + Fintype.card I := by
  let L : (W × (I → K)) →ₗ[K] X :=
    read.comp ((W.subtype.comp (LinearMap.fst K W (I → K))) +
               (H.comp (LinearMap.snd K W (I → K))))
  have hs : Function.Surjective L := by
    intro x
    obtain ⟨c, hc⟩ := charge x
    refine ⟨(⟨place x - H c, hc⟩, c), ?_⟩
    change read (place x - H c + H c) = x
    rw [sub_add_cancel, split]
  have rank := L.finrank_range_le
  have eq : LinearMap.range L = ⊤ := LinearMap.range_eq_top.mpr hs
  rw [eq] at rank
  simpa using rank

omit [FiniteDimensional K V] in
/-- In the quotient, retaining the other columns amounts to allowing
    an arbitrary nuisance subspace. Both options cannot enter it. -/
theorem replaceColumn (U : Submodule K V) (c v : V) (hv : v ∉ U) :
    c ∉ U ∨ c + v ∉ U := by
  by_cases h : c ∈ U
  · right
    intro h'
    exact hv (by simpa using U.sub_mem h' h)
  · exact Or.inl h

#print axioms budget
#print axioms replaceColumn
end Aligned
