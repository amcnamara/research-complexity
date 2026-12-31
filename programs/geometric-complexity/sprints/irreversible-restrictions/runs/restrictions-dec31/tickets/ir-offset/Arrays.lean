import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith

/-! The family X i records all gradient differences of a single gate.
A new independent family adds at most one new ambient direction. -/
namespace Offset

open Module Submodule

variable {I V : Type*} [AddCommGroup V] [Module ℝ V]

def rows (X : ℕ → I → V) (n : ℕ) : Submodule ℝ (I → V) :=
  Submodule.span ℝ (X '' Set.Iio n)

theorem old (X : ℕ → I → V) (n : ℕ) (P : Submodule ℝ V)
    (hp : ∀ j < n, ∀ t, X j t ∈ P)
    (x : I → V) (hx : x ∈ rows X n) : ∀ t, x t ∈ P := by
  induction hx using Submodule.span_induction with
  | mem a ha =>
    obtain ⟨j, hj, rfl⟩ := ha
    exact hp j hj
  | zero => exact fun _ => P.zero_mem
  | add a b _ _ ha hb => exact fun t => P.add_mem (ha t) (hb t)
  | smul c a _ ha => exact fun t => P.smul_mem c (ha t)

theorem arrayBound [Fintype I] [FiniteDimensional ℝ V] (X : ℕ → I → V) (v : ℕ → V) (m : ℕ)
    (step : ∀ i < m, ∀ P : Submodule ℝ V, (∀ j < i, ∀ t, X j t ∈ P) →
       ∀ t, X i t ∈ P ⊔ Submodule.span ℝ {v i}) :
    ∃ P : Submodule ℝ V, (∀ i < m, ∀ t, X i t ∈ P) ∧
      finrank ℝ P ≤ finrank ℝ (rows X m) := by
  induction m with
  | zero =>
    exact ⟨⊥, fun i h => False.elim (Nat.not_lt_zero i h), by simp⟩
  | succ n ih =>
    obtain ⟨P, hp, dim⟩ := ih (fun i hi => step i (Nat.lt_succ_of_lt hi))
    have incl : rows X n ≤ rows X (n+1) :=
      Submodule.span_mono (Set.image_mono (Set.Iio_subset_Iio (Nat.le_succ n)))
    by_cases hx : X n ∈ rows X n
    · refine ⟨P, ?_, dim.trans (Submodule.finrank_mono incl)⟩
      intro i hi
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with h | rfl
      · exact hp i h
      · exact old X _ P hp _ hx
    · have proper : rows X n < rows X (n+1) := by
        refine lt_of_le_of_ne incl ?_
        intro he
        apply hx
        rw [he]
        exact Submodule.subset_span ⟨n, Nat.lt_succ_self n, rfl⟩
      have rise := Submodule.finrank_lt_finrank_of_lt proper
      let Q := Submodule.span ℝ ({v n} : Set V)
      refine ⟨P ⊔ Q, ?_, ?_⟩
      · intro i hi
        rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with h | rfl
        · exact fun t => (show P ≤ P ⊔ Q from le_sup_left) (hp i h t)
        · exact step _ (Nat.lt_succ_self _) P hp
      · have small : finrank ℝ Q ≤ 1 := by
          exact finrank_span_le_card ({v n} : Set V)
        exact (Submodule.finrank_add_le_finrank_add_finrank P Q).trans
          ((Nat.add_le_add dim small).trans rise)

/-- One earlier sign is compared with all probes. Each hinge row is a
linear combination of preceding differences and a multiple of its old gap. -/
theorem hingeStep (P : Submodule ℝ V) (u v : V) (a b : ℝ) (h : u-v ∈ P) :
    a • u - b • v ∈ P ⊔ Submodule.span ℝ {v} := by
  apply Submodule.mem_sup.mpr
  refine ⟨a • (u-v), P.smul_mem a h, (a-b) • v,
    Submodule.smul_mem _ _ (Submodule.mem_span_singleton_self v), ?_⟩
  rw [smul_sub, sub_smul]
  abel

end Offset

#print axioms Offset.old
#print axioms Offset.arrayBound
#print axioms Offset.hingeStep
