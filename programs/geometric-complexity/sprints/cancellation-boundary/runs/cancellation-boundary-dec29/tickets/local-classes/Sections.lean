import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/- Linear part of the pinning and packing argument in rank.md. No convex
   separation theorem or lower bound for the constituent polytopes is assumed
   inside these statements. -/

open Module
namespace Sections

variable {K V I J : Type} [Field K] [AddCommGroup V] [Module K V]
  [FiniteDimensional K V]

/-- Intersecting the direction space with at most its dimension many
coordinate kernels leaves no direction if the full list separates it. -/
theorem pin (A : Submodule K V) (x : J → V →ₗ[K] K)
    (detect : ∀ v ∈ A, (∀ j, x j v = 0) → v = 0) :
    ∃ T : Finset J, T.card ≤ finrank K A ∧
      ∀ v ∈ A, (∀ j ∈ T, x j v = 0) → v = 0 := by
  classical
  by_cases h : ∀ v ∈ A, v = 0
  · exact ⟨∅, Nat.zero_le _, fun v hv _ => h v hv⟩
  push_neg at h
  obtain ⟨v, hv, ne⟩ := h
  have witness : ¬ ∀ j, x j v = 0 := fun bad => ne (detect v hv bad)
  push_neg at witness
  obtain ⟨j, hj⟩ := witness
  let B := A ⊓ LinearMap.ker (x j)
  have small : B < A := by
    refine lt_of_le_of_ne inf_le_left ?_
    intro eq
    have mem : v ∈ B := by rw [eq]; exact hv
    exact hj (LinearMap.mem_ker.mp mem.2)
  have drop := Submodule.finrank_lt_finrank_of_lt small
  have d : ∀ w ∈ B, (∀ k, x k w = 0) → w = 0 :=
    fun w hw => detect w hw.1
  obtain ⟨S, bound, zero⟩ := pin B x d
  refine ⟨insert j S, ?_, ?_⟩
  · exact (Finset.card_insert_le j S).trans
      (le_trans (Nat.succ_le_succ bound) drop)
  · intro w hw equal
    exact zero w ⟨hw, LinearMap.mem_ker.mpr (equal _ (Finset.mem_insert_self ..))⟩
      (fun k hk => equal k (Finset.mem_insert_of_mem hk))
termination_by finrank K A

variable [Fintype I]

/-- A decoder at placement i sees every direction within that placement
and kills the directions at all other placements. -/
theorem pack (U : Submodule K V) (A : I → Submodule K V)
    (inside : ∀ i, A i ≤ U) (D : I → V →ₗ[K] V)
    (recover : ∀ i v, v ∈ A i → D i v = v)
    (mute : ∀ i j, j ≠ i → ∀ v ∈ A j, D i v = 0) :
    ∑ i, finrank K (A i) ≤ finrank K U := by
  classical
  let L : (∀ i, A i) →ₗ[K] U :=
    { toFun := fun v => ⟨∑ i, (v i : V), U.sum_mem fun i _ => inside i (v i).property⟩
      map_add' := by
        intro a b
        ext
        simp [Finset.sum_add_distrib]
      map_smul' := by
        intro c a
        ext
        simp [Finset.smul_sum] }
  have read (i : I) (v : ∀ j, A j) : D i (L v : V) = (v i : V) := by
    change D i (∑ j, (v j : V)) = _
    rw [map_sum, Finset.sum_eq_single i]
    · exact recover i _ (v i).property
    · exact fun j _ h => mute i j h _ (v j).property
    · simp
  have inj : Function.Injective L := by
    intro a b h
    funext i
    exact Subtype.ext ((read i a).symm.trans (by rw [h, read]))
  simpa only [Module.finrank_pi_fintype] using
    (LinearMap.finrank_le_finrank_of_injective inj)

/-- Pin simultaneously in each placement on the same total dimension budget.
Here A i may be the intersection of the section with the tied summand face. -/
theorem pinPacked (U : Submodule K V) (A : I → Submodule K V)
    (inside : ∀ i, A i ≤ U) (D : I → V →ₗ[K] V)
    (recover : ∀ i v, v ∈ A i → D i v = v)
    (mute : ∀ i j, j ≠ i → ∀ v ∈ A j, D i v = 0)
    (x : I → J → V →ₗ[K] K)
    (detect : ∀ i v, v ∈ A i → (∀ j, x i j v = 0) → v = 0) :
    ∃ T : I → Finset J, (∑ i, (T i).card) ≤ finrank K U ∧
      ∀ i v, v ∈ A i → (∀ j ∈ T i, x i j v = 0) → v = 0 := by
  choose T h using fun i => pin (A i) (x i) (detect i)
  exact ⟨T, (Finset.sum_le_sum fun i _ => (h i).1).trans
    (pack U A inside D recover mute), fun i => (h i).2⟩

#print axioms pin
#print axioms pack
#print axioms pinPacked
end Sections
