import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dimension.StrongRankCondition

/-! Two steps of the one-call obstruction. Take X to be the affine
    fiber of the outside readings, with its own topology. -/
namespace CommonLevel
open Set Module

/-- A continuous scalar on a connected output level cannot vary there if
    the entire level has empty interior in the fiber. -/
theorem locked {X : Type*} [TopologicalSpace X] {z : X → ℝ} (hz : Continuous z)
    (post : ℝ → ℝ) (q : ℝ) {s : Set X} (level : ∀ x, x ∈ s ↔ post (z x) = q)
    (conn : IsPreconnected s) (thin : interior s = ∅) :
    ∀ x ∈ s, ∀ y ∈ s, z x = z y := by
  have noRise : ∀ a ∈ s, ∀ b ∈ s, ¬z a < z b := by
    intro a ha b hb h
    have fills := conn.intermediate_value ha hb hz.continuousOn
    have sub : z ⁻¹' Ioo (z a) (z b) ⊆ s := by
      intro w hw
      obtain ⟨u, hu, he⟩ := fills (Ioo_subset_Icc_self hw)
      rw [level, ← he]
      exact (level u).mp hu
    obtain ⟨t, ht, ht'⟩ := exists_between h
    obtain ⟨u, _, hu⟩ := fills (show t ∈ Icc (z a) (z b) from ⟨ht.le, ht'.le⟩)
    have hin : u ∈ z ⁻¹' Ioo (z a) (z b) := by
      rw [mem_preimage, hu]
      exact ⟨ht, ht'⟩
    have hi := interior_maximal sub (isOpen_Ioo.preimage hz) hin
    rw [thin] at hi
    exact hi
  intro x hx y hy
  exact le_antisymm (le_of_not_gt (noRise y hy x hx)) (le_of_not_gt (noRise x hx y hy))

/-- The actual affine input change K into one scalar core must be injective.
    The local identity only requires one common nonzero step per direction.
    The outside decoder may depend on the entire perturbation and the
    common original outside readings. It does not see the test index. -/
theorem fullRank {V E I : Type*} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup E] [Module ℝ E] [Module.Finite ℝ E]
    (K : V →ₗ[ℝ] E) (slope : I → Module.Dual ℝ V)
    (base : I → E) (core : E → ℝ) (readout : V → ℝ → ℝ) (q : ℝ)
    (same : ∀ i j, core (base i) = core (base j))
    (span : ∀ v, (∀ i j, slope i v = slope j v) → v = 0)
    (response : ∀ v, ∃ t : ℝ, t ≠ 0 ∧ ∀ i,
      q + t * slope i v = readout (t • v) (core (base i + t • K v))) :
    finrank ℝ V ≤ finrank ℝ E := by
  apply LinearMap.finrank_le_finrank_of_injective (f := K)
  intro x y eq
  apply sub_eq_zero.mp
  apply span
  intro i j
  have hk : K (x - y) = 0 := by rw [map_sub, eq, sub_self]
  obtain ⟨t, ht, step⟩ := response (x - y)
  have h : q + t * slope i (x - y) = q + t * slope j (x - y) := by
    rw [step i, step j, hk, smul_zero, add_zero, add_zero, same i j]
  exact mul_left_cancel₀ ht (add_left_cancel h)

#print axioms locked
#print axioms fullRank
end CommonLevel
