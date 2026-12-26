import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace TableLaws
open Finset

/-- Conditional on any compatible guess. The hit set contains the union of
    live negative slots and marks except when a group has a deficit. The
    circuit may depend on the seed (for example, via its positive lift).
    There is no independence hypothesis between acceptance and deficits. -/
theorem compareMasks {Ω G α : Type} [DecidableEq α]
    (seeds : Finset Ω) (groups : Finset G)
    (p : Ω → ℝ) (hits : Ω → Finset α) (slot : Ω → G → Finset α)
    (F : Ω → Finset α → ℝ) (bad : Ω → G → ℝ) (cap : ℝ)
    (hp : ∀ w ∈ seeds, 0 ≤ p w)
    (rng : ∀ w ∈ seeds, ∀ I, 0 ≤ F w I ∧ F w I ≤ 1)
    (mono : ∀ w ∈ seeds, Antitone (F w))
    (hb : ∀ w ∈ seeds, ∀ i ∈ groups, 0 ≤ bad w i)
    (covers : ∀ w ∈ seeds, ∀ i ∈ groups, bad w i < 1 → slot w i ⊆ hits w)
    (loss : ∀ i ∈ groups, (∑ w ∈ seeds, p w * bad w i) ≤ cap) :
    (∑ w ∈ seeds, p w * F w (hits w)) - groups.card * cap ≤
      ∑ w ∈ seeds, p w * F w (groups.biUnion (slot w)) := by
  have one : ∀ w ∈ seeds, F w (hits w) ≤
      F w (groups.biUnion (slot w)) + ∑ i ∈ groups, bad w i := by
    intro w hw
    by_cases h : ∀ i ∈ groups, bad w i < 1
    · apply le_add_of_le_of_nonneg _ (sum_nonneg (hb w hw))
      apply mono w hw
      intro a ha
      obtain ⟨i, hi, hat⟩ := mem_biUnion.mp ha
      exact covers w hw i hi (h i hi) hat
    · push_neg at h
      obtain ⟨i, hi, hm⟩ := h
      apply le_add_of_nonneg_of_le (rng w hw _).1
      exact (rng w hw _).2.trans (hm.trans (single_le_sum (hb w hw) hi))
  apply sub_le_iff_le_add.mpr
  calc
    _ ≤ ∑ w ∈ seeds, p w * (F w (groups.biUnion (slot w)) + ∑ i ∈ groups, bad w i) :=
      sum_le_sum fun w hw => mul_le_mul_of_nonneg_left (one w hw) (hp w hw)
    _ = (∑ w ∈ seeds, p w * F w (groups.biUnion (slot w))) +
        ∑ i ∈ groups, ∑ w ∈ seeds, p w * bad w i := by
      simp only [mul_add, mul_sum, sum_add_distrib]
      rw [sum_comm (s := seeds) (t := groups)]
    _ ≤ _ := by
      apply add_le_add le_rfl
      simpa using (sum_le_sum loss)

/-- The same estimate gives a large common population and a good entry
    in a greedy step on the remaining word/challenge relation. -/
theorem fraction {X : Type} (U : Finset X) (f : X → ℝ) (a : ℝ) (ha : 0 ≤ a)
    (cap : ∀ x ∈ U, f x ≤ 1)
    (avg : (U.card : ℝ) * (2*a) ≤ ∑ x ∈ U, f x) :
    (U.card : ℝ) * a ≤ (U.filter (fun x => a ≤ f x)).card := by
  have h := calc
    _ ≤ ∑ x ∈ U, f x := avg
    _ ≤ ∑ x ∈ U, (a + if a ≤ f x then (1:ℝ) else 0) := by
      apply sum_le_sum
      intro x hx
      split
      · exact le_add_of_nonneg_of_le ha (cap x hx)
      · linarith
    _ = (U.card : ℝ)*a + (U.filter (fun x => a ≤ f x)).card := by
      rw [sum_add_distrib, ← sum_filter]
      simp
  linarith

#print axioms compareMasks
#print axioms fraction
end TableLaws
