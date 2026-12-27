import Mathlib.LinearAlgebra.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Outside observations missed by at most one other receiver give independent
residual directions after removing the common kernel. -/
namespace MeanFive
open LinearMap Finset

variable {F V I J : Type} [Field F] [AddCommGroup V] [Module F V]
    [Fintype I]

/-- No cancellation between different receivers outside the common kernel. -/
theorem separate (f : V →ₗ[F] (J → F)) (miss : I → Set J)
    (apart : ∀ i k, i ≠ k → Disjoint (miss i) (miss k))
    (x : I → V) (seen : ∀ i j, j ∉ miss i → f (x i) j = 0)
    (relation : (∑ i, x i) ∈ ker f) : ∀ i, x i ∈ ker f := by
  classical
  intro i
  apply mem_ker.mpr
  ext j
  by_cases hj : j ∈ miss i
  · have zero := congrFun (mem_ker.mp relation) j
    rw [map_sum, Finset.sum_apply] at zero
    rw [sum_eq_single i] at zero
    · exact zero
    · intro k _ hk
      exact seen k j fun h => Set.disjoint_left.mp (apart k i hk) h hj
    · simp
  · exact seen i j hj

/-- Choosing a complement to the common kernel in each leaf gives a direct sum. -/
theorem complement (f : V →ₗ[F] (J → F)) (miss : I → Set J)
    (apart : ∀ i k, i ≠ k → Disjoint (miss i) (miss k))
    (E : I → Submodule F V)
    (disjoint : ∀ i, Disjoint (E i) (ker f))
    (seen : ∀ i, ∀ v ∈ E i, ∀ j, j ∉ miss i → f v j = 0)
    (x : I → V) (mem : ∀ i, x i ∈ E i)
    (rel : (∑ i, x i) ∈ ker f) : ∀ i, x i = 0 := by
  have h := separate f miss apart x (fun i => seen i (x i) (mem i)) rel
  exact fun i => (Submodule.disjoint_def.mp (disjoint i)) (x i) (mem i) (h i)

#print axioms separate
#print axioms complement
end MeanFive
