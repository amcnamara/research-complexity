import Mathlib.Data.Real.Basic
import Mathlib.Algebra.CharZero.Infinite
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Set.Finite.Lattice
import Mathlib.Tactic.Linarith

namespace IrObservable
open Module

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
    [AddCommGroup W] [Module ℝ W] [FiniteDimensional ℝ W]

/-- P is the actual projection. Q is the representative with the same
list of open pieces. L spans the ambient differences for one combination. -/
theorem changeProjection (P Q : V →ₗ[ℝ] W) (L : Submodule ℝ V)
    (S : Submodule ℝ W) (small : L.map P ≤ S) :
    finrank ℝ (L.map Q) ≤ finrank ℝ S + finrank ℝ (LinearMap.ker P) := by
  let f := P.comp L.subtype
  have image : LinearMap.range f ≤ S := by
    rintro _ ⟨x, rfl⟩
    exact small ⟨x, x.property, rfl⟩
  have null : (LinearMap.ker f).map L.subtype ≤ LinearMap.ker P := by
    rintro _ ⟨x, hx, rfl⟩
    exact hx
  have kn := Submodule.finrank_mono null
  rw [Submodule.finrank_map_subtype_eq] at kn
  exact (Submodule.finrank_map_le Q L).trans
    (f.finrank_range_add_finrank_ker.symm.trans_le
      (Nat.add_le_add (Submodule.finrank_mono image) kn))

variable {I : Type*}

omit [FiniteDimensional ℝ V] in

/-- Move along a single line to add another subspace to the exclusions. -/
theorem avoidFinite (K : I → Submodule ℝ V) (proper : ∀ i, K i ≠ ⊤)
    (s : Finset I) : ∃ x : V, ∀ i ∈ s, x ∉ K i := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert i s _ ih =>
    obtain ⟨x, hx⟩ := ih
    by_cases hi : x ∈ K i
    · obtain ⟨y, hy⟩ : ∃ y, y ∉ K i := by
        by_contra! h
        exact proper i (top_unique fun y _ => h y)
      let bad (j : I) := {t : ℝ | x + t • y ∈ K j}
      have scar : ∀ j ∈ s, (bad j).Finite := by
        intro j hj
        apply Set.Subsingleton.finite
        intro a ha b hb
        by_contra h
        have sub : (a-b) • y ∈ K j := by
          rw [sub_smul]
          simpa using (K j).sub_mem (show x + a • y ∈ K j from ha)
            (show x + b • y ∈ K j from hb)
        have yin := ((K j).smul_mem_iff (sub_ne_zero.mpr h)).mp sub
        have hmem := (K j).sub_mem (show x + a • y ∈ K j from ha) ((K j).smul_mem a yin)
        exact hx j hj (by simpa using hmem)
      have fin := (s.finite_toSet.biUnion scar).insert (0 : ℝ)
      obtain ⟨t, ht⟩ := fin.exists_not_mem
      refine ⟨x + t • y, ?_⟩
      intro j hj hin
      rcases Finset.mem_insert.mp hj with rfl | hj
      · have nt : t ≠ 0 := fun h => ht (Or.inl h)
        exact hy (((K j).smul_mem_iff nt).mp
          (by simpa using (K j).sub_mem hin hi))
      · exact ht (Or.inr (Set.mem_iUnion₂.mpr ⟨j, hj, hin⟩))
    · exact ⟨x, by simpa [hi] using hx⟩

/-- One extension step common to all exception spaces. The new vector
is independent of the old subspace modulo each exception space. -/
theorem nextReading [Fintype I] (K : I → Submodule ℝ V) (U : Submodule ℝ V)
    (room : ∀ i, finrank ℝ U + finrank ℝ (K i) < finrank ℝ V) :
    ∃ x : V, ∀ i, x ∉ U ⊔ K i := by
  have proper : ∀ i, U ⊔ K i ≠ ⊤ := by
    intro i h
    have eq := Submodule.finrank_sup_add_finrank_inf_eq U (K i)
    rw [h, finrank_top] at eq
    exact (not_lt_of_ge (eq ▸ Nat.le_add_right _ _)) (room i)
  obtain ⟨x, hx⟩ := avoidFinite _ proper Finset.univ
  exact ⟨x, fun i => hx i (Finset.mem_univ i)⟩

#print axioms changeProjection
#print axioms avoidFinite
#print axioms nextReading
end IrObservable
