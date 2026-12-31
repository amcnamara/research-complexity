import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Two later payloads suffice as witnesses in one stage. -/
namespace RegisterHelpers

theorem two (s : Finset ℕ) (good : ℕ → ℕ → Prop)
    (trip : ∀ i ∈ s, ∀ j ∈ s, ∀ k ∈ s, i < j → j < k →
      good i j ∨ good i k ∨ good j k) :
    ∃ hs : Finset ℕ, hs ⊆ s ∧ hs.card ≤ 2 ∧
      ∀ i ∈ s, i ∉ hs → ∃ j ∈ hs, i < j ∧ good i j := by
  classical
  by_cases ne : s.Nonempty
  · let k := s.max' ne
    have ks : k ∈ s := s.max'_mem ne
    have earlier : ∀ i ∈ s, i ≠ k → i < k :=
      fun i hi e => lt_of_le_of_ne (Finset.le_max' s i hi) e
    let bad := s.filter fun i => i < k ∧ ¬ good i k
    by_cases more : bad.Nonempty
    · let j := bad.max' more
      have jbad : j ∈ bad := bad.max'_mem more
      obtain ⟨js,jk,miss⟩ := Finset.mem_filter.mp jbad
      refine ⟨{j,k}, ?_, ?_, ?_⟩
      · intro i hi
        rcases Finset.mem_insert.mp hi with rfl | h
        · exact js
        · exact Finset.mem_singleton.mp h ▸ ks
      · exact (Finset.card_insert_le j {k}).trans (by simp)
      · intro i his off
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at off
        have ik := earlier i his off.2
        by_cases g : good i k
        · exact ⟨k, by simp, ik, g⟩
        · have ib : i ∈ bad := Finset.mem_filter.mpr ⟨his,ik,g⟩
          have ij : i < j := lt_of_le_of_ne (Finset.le_max' bad i ib) off.1
          exact ⟨j, by simp, ij, (trip i his j js k ks ij jk).resolve_right
            (not_or.mpr ⟨g,miss⟩)⟩
    · refine ⟨{k}, Finset.singleton_subset_iff.mpr ks, by simp, ?_⟩
      intro i hi off
      have ik := earlier i hi (by simpa using off)
      refine ⟨k, Finset.mem_singleton_self k, ik, ?_⟩
      exact of_not_not fun ng => more ⟨i,Finset.mem_filter.mpr ⟨hi,ik,ng⟩⟩
  · exact ⟨∅, Finset.empty_subset _, by simp, fun i hi => (ne ⟨i,hi⟩).elim⟩

/-- The helper spending fits the original cut budget with this choice of threshold. -/
theorem budget (cost t B w H E : ℝ) (hw : 2*B*t*w ≤ E) (hh : B*H + E ≤ cost) :
    B*(H+2*t*w) ≤ cost := by linarith

#print axioms two
#print axioms budget
end RegisterHelpers
