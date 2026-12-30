import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Set.Pairwise.Basic

namespace Overlap

open Module

/-- Each equation has at most b row labels. A simultaneous solution for
    every disjoint collection yields one reference vector valid away from
    at most b times the dimension many rows. -/
theorem reference {I J M : Type*} [AddCommGroup M] [Module ℝ M]
    [FiniteDimensional ℝ M]
    (lhs : I → M →ₗ[ℝ] ℝ) (rhs : I → ℝ) (tag : I → Finset J)
    (b : ℕ) (size : ∀ i, (tag i).card ≤ b)
    (ok : ∀ s : Set I, s.PairwiseDisjoint tag →
      ∃ x : M, ∀ i ∈ s, lhs i x = rhs i) :
    ∃ (mark : Finset J) (x : M), mark.card ≤ b * finrank ℝ M ∧
      ∀ i, Disjoint mark (tag i) → lhs i x = rhs i := by
  classical
  let K (s : Set I) := ⨅ i ∈ s, LinearMap.ker (lhs i)
  have mem (s : Set I) (x : M) : x ∈ K s ↔ ∀ i ∈ s, lhs i x = 0 := by
    simp [K, Submodule.mem_iInf]
  suffices step : ∀ k : ℕ, ∀ (s : Set I) (m : Finset J),
      s.PairwiseDisjoint tag → (∀ i ∈ s, tag i ⊆ m) → finrank ℝ (K s) ≤ k →
      ∃ (mark : Finset J) (x : M), mark.card ≤ m.card + b * k ∧
        ∀ i, Disjoint mark (tag i) → lhs i x = rhs i by
    simpa using step (finrank ℝ M) ∅ ∅ (by simp) (by simp) (Submodule.finrank_le _)
  intro k
  induction k using Nat.strong_induction_on with
  | h k ih =>
    intro s m hs hm hk
    obtain ⟨x, hx⟩ := ok s hs
    by_cases good : ∀ i, Disjoint m (tag i) → lhs i x = rhs i
    · exact ⟨m, x, Nat.le_add_right _ _, good⟩
    push_neg at good
    obtain ⟨i, hi, bad⟩ := good
    have hs' : (insert i s).PairwiseDisjoint tag := by
      refine Set.pairwiseDisjoint_insert.mpr ⟨hs, ?_⟩
      exact fun j hj _ => (hi.mono_left (hm j hj)).symm
    obtain ⟨y, hy⟩ := ok _ hs'
    have shrinks : K (insert i s) < K s := by
      refine lt_iff_le_not_le.mpr ⟨?_, ?_⟩
      · intro z hz
        exact (mem _ _).mpr fun j hj =>
          (mem _ _).mp hz j (Set.mem_insert_of_mem i hj)
      · intro le
        have sub : x - y ∈ K s := by
          refine (mem _ _).mpr ?_
          intro j hj
          rw [map_sub, hx j hj, hy j (Set.mem_insert_of_mem i hj), sub_self]
        have zero := (mem _ _).mp (le sub) i (Set.mem_insert _ _)
        rw [map_sub, hy i (Set.mem_insert _ _), sub_eq_zero] at zero
        exact bad zero
    have hk' := lt_of_lt_of_le (Submodule.finrank_lt_finrank_of_lt shrinks) hk
    have cover : ∀ j ∈ insert i s, tag j ⊆ m ∪ tag i := by
      intro j hj
      rcases Set.mem_insert_iff.mp hj with rfl | old
      · exact Finset.subset_union_right
      · exact (hm j old).trans Finset.subset_union_left
    obtain ⟨mark, z, count, eq⟩ := ih _ hk' _ _ hs' cover le_rfl
    refine ⟨mark, z, count.trans ?_, eq⟩
    have budget := Nat.mul_le_mul_left b hk'
    rw [Nat.mul_succ] at budget
    have h := Finset.card_union_le m (tag i)
    have hi' := size i
    omega

#print axioms reference

end Overlap
