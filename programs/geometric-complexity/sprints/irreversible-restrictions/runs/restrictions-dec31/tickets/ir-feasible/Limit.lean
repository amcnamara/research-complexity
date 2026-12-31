import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

open Module
namespace GroupLimit

variable {V I : Type} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- A dimension excess in the total span can be witnessed by adding
    one group at a time. The groups need not be disjoint. -/
theorem witness (W : I → Submodule ℝ V) (k : ℕ)
    (big : k ≤ finrank ℝ ↥(⨆ i, W i)) :
    ∃ s : Finset I, s.card ≤ k ∧ k ≤ finrank ℝ ↥(⨆ i ∈ s, W i) := by
  classical
  induction k with
  | zero => exact ⟨∅, le_rfl, Nat.zero_le _⟩
  | succ k ih =>
    obtain ⟨s, hs, h⟩ := ih (by omega)
    let U : Submodule ℝ V := ⨆ i ∈ s, W i
    change k ≤ finrank ℝ U at h
    by_cases enough : k+1 ≤ finrank ℝ U
    · exact ⟨s, by omega, enough⟩
    have more : ∃ i, ¬ W i ≤ U := by
      by_contra! bad
      have hle : (⨆ i, W i) ≤ U := iSup_le bad
      have dim := Submodule.finrank_mono hle
      omega
    obtain ⟨i, hi⟩ := more
    refine ⟨insert i s, (Finset.card_insert_le i s).trans (Nat.add_le_add_right hs 1), ?_⟩
    have grow : U < ⨆ j ∈ insert i s, W j := by
      have inc (j : I) (hj : j ∈ insert i s) : W j ≤ ⨆ k ∈ insert i s, W k := by
        exact le_iSup₂_of_le j hj le_rfl
      have sub : U ≤ ⨆ k ∈ insert i s, W k :=
        iSup₂_le fun j hj => inc j (Finset.mem_insert_of_mem hj)
      refine lt_of_le_of_ne sub fun eq => ?_
      exact hi ((inc i (Finset.mem_insert_self i s)).trans eq.ge)
    exact Nat.succ_le_of_lt (lt_of_le_of_lt h (Submodule.finrank_lt_finrank_of_lt grow))

theorem joint (W : I → Submodule ℝ V) (loss : ℕ)
    (check : ∀ s : Finset I, s.card ≤ loss+1 →
      finrank ℝ ↥(⨆ i ∈ s, W i) ≤ loss) :
    finrank ℝ ↥(⨆ i, W i) ≤ loss := by
  by_contra! bad
  obtain ⟨s, hs, h⟩ := witness W (loss+1) bad
  have := check s hs
  omega

#print axioms witness
#print axioms joint
end GroupLimit
