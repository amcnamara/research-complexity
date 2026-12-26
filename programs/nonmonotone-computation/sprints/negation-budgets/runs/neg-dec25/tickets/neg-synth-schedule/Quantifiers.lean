import Std

/- The fixed-deletion statements can range over arbitrary (even
   noncomputable) budget functions. Their witnesses can vary with n
   and the sampled budget. No circuit existence is assumed by Lean. -/
namespace Schedule

def Often (P : Nat → Prop) := ∀ n₀, ∃ n, n₀ ≤ n ∧ P n

/-- If every admissible schedule succeeds at unbounded lengths, then
    there are unbounded lengths where every admissible value succeeds.
    This does not exchange quantifiers inside good. -/
theorem common_length {I : Type} (allowed good : Nat → I → Prop)
    (inh : ∀ n, ∃ i, allowed n i)
    (h : ∀ s : Nat → I, (∀ n, allowed n (s n)) → Often (fun n => good n (s n))) :
    Often (fun n => ∀ i, allowed n i → good n i) := by
  classical
  have pick : ∀ n, ∃ i, allowed n i ∧ (good n i → ∀ j, allowed n j → good n j) := by
    intro n
    by_cases ok : ∃ i, allowed n i ∧ ¬ good n i
    · obtain ⟨i, hi, bad⟩ := ok
      exact ⟨i, hi, fun hg => (bad hg).elim⟩
    · obtain ⟨i, hi⟩ := inh n
      refine ⟨i, hi, fun _ j hj => ?_⟩
      exact Classical.byContradiction fun bad => ok ⟨j, hj, bad⟩
  let s := fun n => Classical.choose (pick n)
  have hs := h s (fun n => (Classical.choose_spec (pick n)).1)
  intro n₀
  obtain ⟨n, hn, hg⟩ := hs n₀
  exact ⟨n, hn, (Classical.choose_spec (pick n)).2 hg⟩

/-- A genuine growing allowance inherits cofinal hardness for each
    *fixed* requested power. No rate depending on n is obtained. -/
theorem fixed_to_growing (hard : Nat → Nat → Nat → Prop) (loss : Nat → Nat)
    (mono : ∀ e n d d', d ≤ d' → hard e n d → hard e n d')
    (fixed : ∀ e, ∃ d, Often (fun n => hard e n d))
    (grows : ∀ d, ∃ n₀, ∀ n, n₀ ≤ n → d ≤ loss n) :
    ∀ e, Often (fun n => hard e n (loss n)) := by
  intro e floor
  obtain ⟨d, hd⟩ := fixed e
  obtain ⟨n₀, hg⟩ := grows d
  obtain ⟨n, hn, h⟩ := hd (max floor n₀)
  exact ⟨n, Nat.le_trans (Nat.le_max_left _ _) hn,
    mono e n d _ (hg n (Nat.le_trans (Nat.le_max_right _ _) hn)) h⟩

#print axioms common_length
#print axioms fixed_to_growing
end Schedule
