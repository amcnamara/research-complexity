import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic

namespace ResampledReadings
open Finset

variable {E F G : Type*} [AddCommGroup E] [Module ℝ E]
  [AddCommGroup F] [Module ℝ F] [AddCommGroup G] [Module ℝ G]

/-- In (6), the projection for a member kills every other partial image.
Injectivity after these projections gives independence on the shared inputs. -/
theorem separate {ι : Type*} [Fintype ι] (V : ι → E →ₗ[ℝ] F)
    (Q : ι → F →ₗ[ℝ] G) (read : ∀ i, Function.Injective ((Q i).comp (V i)))
    (kill : ∀ i j, j ≠ i → ∀ x, Q i (V j x) = 0) :
    Function.Injective (fun x : ι → E => ∑ i, V i (x i)) := by
  classical
  intro x y h
  funext i
  have use (w : ι → E) : Q i (∑ j, V j (w j)) = Q i (V i (w i)) := by
    rw [map_sum, sum_eq_single i]
    · intro j _ hj
      exact kill i j hj (w j)
    · simp
  apply read i
  exact (use x).symm.trans ((congrArg (Q i) h).trans (use y))

/-- The two independence checks of (10) both use a last nonzero batch.
A batch evaluation annihilates all earlier contributions. -/
theorem last_batch {ι : Type*} [LinearOrder ι] [Fintype ι]
    (V : ι → E →ₗ[ℝ] F) (Q : ι → F →ₗ[ℝ] G)
    (read : ∀ i, Function.Injective ((Q i).comp (V i)))
    (kill : ∀ i j, j < i → ∀ x, Q i (V j x) = 0)
    (x : ι → E) (h : ∑ j, V j (x j) = 0) : ∀ i, x i = 0 := by
  classical
  intro a
  by_contra ha
  let s := univ.filter (fun j => x j ≠ 0)
  have ne : s.Nonempty := ⟨a, mem_filter.mpr ⟨mem_univ _, ha⟩⟩
  let i := s.max' ne
  have hi : x i ≠ 0 := (mem_filter.mp (max'_mem s ne)).2
  have t := congrArg (Q i) h
  rw [map_sum, map_zero, sum_eq_single i] at t
  · apply hi
    apply read i
    simpa only [LinearMap.comp_apply, map_zero] using t
  · intro j _ hj
    by_cases hzero : x j = 0
    · simp [hzero]
    · exact kill i j (lt_of_le_of_ne (le_max' s j
        (mem_filter.mpr ⟨mem_univ _, hzero⟩)) hj) (x j)
  · simp

#print axioms ResampledReadings.separate
#print axioms ResampledReadings.last_batch
end ResampledReadings
