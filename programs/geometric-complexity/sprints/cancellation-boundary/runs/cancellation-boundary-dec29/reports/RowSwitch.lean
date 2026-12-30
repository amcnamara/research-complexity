import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

namespace RowSwitch

open Matrix
variable {ι K : Type*} [Fintype ι] [DecidableEq ι] [CommRing K]

/-- Replace any specified columns of a nonsingular matrix one at a time by
    either a baseline column or the baseline plus the original column. -/
theorem change (C : Matrix ι ι K) (s : Finset ι) (V : Matrix ι ι K)
    (hv : V.det ≠ 0) :
    ∃ M : Matrix ι ι K, M.det ≠ 0 ∧
      (∀ j ∈ s, (∀ i, M i j = C i j) ∨ (∀ i, M i j = C i j + V i j)) ∧
      (∀ j ∉ s, ∀ i, M i j = V i j) := by
  induction s using Finset.induction_on with
  | empty => exact ⟨V, hv, by simp, by simp⟩
  | @insert j s hj ih =>
    obtain ⟨A, ha, hs, ht⟩ := ih
    have hex : ∃ x : ι → K, (A.updateCol j x).det ≠ 0 ∧
        ((∀ i, x i = C i j) ∨ (∀ i, x i = C i j + V i j)) := by
      by_cases h : (A.updateCol j (fun i => C i j)).det = 0
      · refine ⟨(fun i => C i j) + (fun i => A i j), ?_, Or.inr ?_⟩
        · rw [det_updateCol_add, h, zero_add, updateCol_eq_self]
          exact ha
        · intro i
          exact congrArg (C i j + ·) (ht j hj i)
      · exact ⟨_, h, Or.inl fun _ => rfl⟩
    obtain ⟨x, hx, hx'⟩ := hex
    refine ⟨A.updateCol j x, hx, ?_, ?_⟩
    · intro k hk
      rcases Finset.mem_insert.mp hk with rfl | hks
      · simp only [updateCol_self]
        exact hx'
      · have hkj : k ≠ j := fun he => hj (he ▸ hks)
        simp only [updateCol_ne hkj]
        exact hs k hks
    · intro k hk i
      have hkj : k ≠ j := fun he => hk (Finset.mem_insert.mpr (.inl he))
      rw [updateCol_ne hkj]
      exact ht k (fun h => hk (Finset.mem_insert_of_mem h)) i

#print axioms change
end RowSwitch
