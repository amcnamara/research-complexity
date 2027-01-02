import Mathlib.Analysis.Convex.Radon
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReadoutCost

open Module Set

/-- The center passes all ordinary blocks. If adding the reader's
    disagreement set is impossible, only b ordinary blocks are needed. -/
theorem blocker {ι E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
    (s : Finset ι) (r : ι) (F : ι → Set E)
    (hc : ∀ i ∈ s, Convex ℝ (F i))
    (hcenter : ∃ x, ∀ i ∈ s, i ≠ r → x ∈ F i)
    (hexcl : ¬ (⋂ i ∈ s, F i).Nonempty) :
    ∃ t ⊆ s, t.card ≤ finrank ℝ E ∧ ¬ ∃ x ∈ F r, ∀ i ∈ t, x ∈ F i := by
  classical
  obtain ⟨I, hI, hk, hn⟩ : ∃ I ⊆ s, I.card ≤ finrank ℝ E + 1 ∧
      ¬ (⋂ i ∈ I, F i).Nonempty := by
    by_contra! h
    exact hexcl (Convex.helly_theorem' hc h)
  have hr : r ∈ I := by
    by_contra ha
    obtain ⟨x, hx⟩ := hcenter
    apply hn
    exact ⟨x, mem_iInter₂.mpr (fun i hi =>
      hx i (hI hi) (by rintro rfl; exact ha hi))⟩
  refine ⟨I.erase r, (Finset.erase_subset r I).trans hI, ?_, ?_⟩
  · rw [Finset.card_erase_of_mem hr]
    omega
  · rintro ⟨x, hxr, hx⟩
    apply hn
    refine ⟨x, mem_iInter₂.mpr ?_⟩
    intro i hi
    by_cases e : i = r
    · rw [e]
      exact hxr
    exact hx i (Finset.mem_erase.mpr ⟨e, hi⟩)

/-- On masks with one or two toggles, a pad-pair statistic counts
    exactly the mixed double with both indicated pads absent. -/
theorem pad (r a b : ℝ)
    (h : (r = 0 ∧ a*b = 0) ∨ r = 1 ∨ (r = 2 ∧ a = 1 ∧ b = 1)) :
    a*b+r*(1-a-b)+r*(r-1)/2 = if r = 1 then (1-a)*(1-b) else 0 := by
  rcases h with ⟨rfl, hz⟩|rfl|⟨rfl,rfl,rfl⟩
  · simp [hz]
  · rw [if_pos rfl]
    ring
  · rw [if_neg (by norm_num)]
    ring

/-- An integer toggle loss can vanish only
    on one or two toggles. -/
theorem toggle (n : ℕ) (h : ((n : ℝ)-1)*((n : ℝ)-2) = 0) :
    n = 1 ∨ n = 2 := by
  rcases mul_eq_zero.mp h with h|h
  · exact Or.inl (by exact_mod_cast sub_eq_zero.mp h)
  · exact Or.inr (by exact_mod_cast sub_eq_zero.mp h)

#print axioms blocker
#print axioms pad
#print axioms toggle
end ReadoutCost
