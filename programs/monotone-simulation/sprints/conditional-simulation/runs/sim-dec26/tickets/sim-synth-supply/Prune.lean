import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Supply
open Finset

/-- On any word, a genuine count and a lower certificate for it suffice
    to justify every passing mark in a two-sided classification. -/
theorem determined (trueCount seen other total cut : ℕ)
    (lower : seen ≤ trueCount) (upper : trueCount + other ≤ total)
    (passes : cut ≤ seen ∨ total < cut+other) :
    (cut ≤ seen ↔ cut ≤ trueCount) ∧ (total < cut+other ↔ trueCount < cut) := by
  omega

/-- Avoid narrow intervals around the few ambiguous degrees. -/
theorem clearCut {ι : Type} (possible : Finset ℕ) (rare : Finset ι)
    (lost : ι → Finset ℕ) (d : ℕ)
    (short : ∀ x ∈ rare, (lost x).card ≤ d)
    (room : rare.card * d < possible.card) :
    ∃ j ∈ possible, ∀ x ∈ rare, j ∉ lost x := by
  have small : (rare.biUnion lost).card < possible.card := by
    refine lt_of_le_of_lt card_biUnion_le ?_
    refine lt_of_le_of_lt (sum_le_sum short) ?_
    simpa using room
  obtain ⟨j, hj, outside⟩ := exists_mem_not_mem_of_card_lt_card small
  exact ⟨j,hj,fun x hx h => outside (mem_biUnion.mpr ⟨x,hx,h⟩)⟩

/-- For each extra protect all missing pairs or just enough to force
    exclusion. This counts distinct old positions, including shared ones. -/
theorem payment {ι E : Type} [DecidableEq E] (extra : Finset ι)
    (chosen : ι → Finset E) (b : ℕ)
    (small : extra.card ≤ 2*b)
    (quota : ∀ i ∈ extra, (chosen i).card ≤ 2*b+1) :
    (extra.biUnion chosen).card ≤ 2*b*(2*b+1) := by
  refine card_biUnion_le.trans ((sum_le_sum quota).trans ?_)
  simpa using Nat.mul_le_mul_right (2*b+1) small

/-- Each missing pair surviving both cuts is saved by an extra.
    The witness clique uses none of these pairs. -/
theorem visible {ι E : Type} [DecidableEq E] (extra : Finset ι)
    (incident saved : ι → Finset E)
    (missing retained : Finset E) (b : ℕ)
    (cover : ∀ e ∈ missing, ∃ i ∈ extra, e ∈ incident i)
    (paid : ∀ i ∈ extra, (incident i).card ≤ 2*b → incident i ⊆ saved i)
    (light : ∀ i ∈ extra, ∀ e ∈ incident i, e ∈ retained →
      (incident i).card ≤ 2*b) :
    missing ∩ retained ⊆ extra.biUnion saved := by
  intro e he
  obtain ⟨m, pass⟩ := mem_inter.mp he
  obtain ⟨i, hi, ei⟩ := cover e m
  exact mem_biUnion.mpr ⟨i, hi, paid i hi (light i hi e ei pass) ei⟩

/-- On a forced old zero only a genuinely fixed group can reveal its
    absence when the corresponding live negative is erased. -/
theorem forced (d reads : ℕ) (fixed : Prop) (vis : d ≤ reads)
    (erased : ¬ fixed → reads < d) : fixed := by
  by_contra h
  exact (Nat.not_le.mpr (erased h)) vis

#print axioms determined
#print axioms clearCut
#print axioms payment
#print axioms visible
#print axioms forced
end Supply
