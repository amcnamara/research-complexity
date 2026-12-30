import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Basic
import Mathlib.Logic.Function.Basic

namespace MixedGroups

/-- For each of the listed maxima, find a now fixed row dominating
    every possible contribution of each still free row. Existence
    of the maximum on each star is a premise. -/
theorem freeze {I X C : Type*} [DecidableEq I] (f : C → I → X → ℝ)
    (attains : ∀ (s : Finset I) (c : C), s.Nonempty →
      ∃ i ∈ s, ∃ x : X, ∀ j ∈ s, ∀ y, f c j y ≤ f c i x)
    (cs : List C) (s : Finset I) (u : I → X) (enough : cs.length ≤ s.card) :
    ∃ t : Finset I, ∃ v : I → X,
      t ⊆ s ∧ s.card ≤ t.card + cs.length ∧ (∀ i ∉ s, v i = u i) ∧
      ∀ c ∈ cs, ∃ i ∈ s, i ∉ t ∧ ∀ j ∈ t, ∀ y, f c j y ≤ f c i (v i) := by
  induction cs generalizing s u with
  | nil => exact ⟨s, u, Finset.Subset.refl _, by simp, by simp, by simp⟩
  | cons c cs ih =>
    rw [List.length_cons] at enough
    obtain ⟨i, his, x, hi⟩ := attains s c (Finset.card_pos.mp (by omega))
    have herase : i ∉ s.erase i := by simp
    have he := Finset.card_erase_of_mem his
    obtain ⟨t, v, ht, hcard, hout, hdom⟩ :=
      ih (s.erase i) (Function.update u i x) (by omega)
    have sub : t ⊆ s := ht.trans (Finset.erase_subset _ _)
    refine ⟨t, v, sub, ?_, ?_, ?_⟩
    · rw [List.length_cons]
      omega
    · intro j hj
      have hji : j ≠ i := by
        intro h
        exact hj (h.symm ▸ his)
      rw [hout j (fun h => hj ((Finset.erase_subset i s) h)), Function.update_of_ne hji]
    · intro d hd
      rcases List.mem_cons.mp hd with rfl | hds
      · refine ⟨i, his, fun h => herase (ht h), ?_⟩
        intro j hj y
        rw [hout i herase, Function.update_self]
        exact hi j (sub hj) y
      · obtain ⟨j, hj, hnot, hmax⟩ := hdom d hds
        exact ⟨j, (Finset.erase_subset i s) hj, hnot, hmax⟩

#print axioms freeze
end MixedGroups
