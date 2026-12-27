import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Algebra.Field.ZMod

/-! Choose just one stub per unmarked edge, keeping the marks and a
nonsingular minor of the transposed incidence matrix. -/
namespace StubChoice

open Matrix
variable {I : Type} [Fintype I] [DecidableEq I]

theorem orient (left right : I → I → ZMod 2) (S : Finset I)
    (A : Matrix I I (ZMod 2)) (nz : A.det ≠ 0)
    (rows : ∀ i ∈ S, A i = left i + right i) :
    ∃ B : Matrix I I (ZMod 2), B.det ≠ 0 ∧
      (∀ i ∉ S, B i = A i) ∧ (∀ i ∈ S, B i = left i ∨ B i = right i) := by
  induction S using Finset.induction_on generalizing A with
  | empty => exact ⟨A, nz, fun _ _ => rfl, by simp⟩
  | @insert j S hj ih =>
    have hdet : (A.updateRow j (left j)).det ≠ 0 ∨
        (A.updateRow j (right j)).det ≠ 0 := by
      by_contra! h
      have eq := Matrix.det_updateRow_add A j (left j) (right j)
      rw [← rows j (Finset.mem_insert_self j S), updateRow_eq_self, h.1, h.2,
        add_zero] at eq
      exact nz eq
    obtain ⟨u, hu, nn⟩ : ∃ u, (u = left j ∨ u = right j) ∧
        (A.updateRow j u).det ≠ 0 := by
      rcases hdet with h | h
      · exact ⟨_, Or.inl rfl, h⟩
      · exact ⟨_, Or.inr rfl, h⟩
    have keeps : ∀ i ∈ S, (A.updateRow j u) i = left i + right i := by
      intro i hi
      have h : i ≠ j := by rintro rfl; exact hj hi
      simpa only [updateRow_ne h] using rows i (Finset.mem_insert_of_mem hi)
    obtain ⟨B, hB, same, good⟩ := ih _ nn keeps
    refine ⟨B, hB, ?_, ?_⟩
    · intro i hi
      simp only [Finset.mem_insert, not_or] at hi
      rw [same i hi.2, updateRow_ne hi.1]
    · intro i hi
      rcases Finset.mem_insert.mp hi with rfl | hi
      · rw [same _ hj, updateRow_self]
        exact hu
      · exact good i hi

#print axioms orient
end StubChoice
