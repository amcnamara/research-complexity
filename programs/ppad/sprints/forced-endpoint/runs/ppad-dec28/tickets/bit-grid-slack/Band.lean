import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

/-! A degree condition on inward faces propagates an identity on a band
one layer at a time. For a swap the tested function is the difference
of the rounded table and its transposed copy. -/

namespace SlackBand
open Finset
variable {I X : Type} [DecidableEq I]

/-- Evaluation of a multilinear polynomial of degree below the face dimension.
The face coordinates are indicators of the positions flipped from the base. -/
def Low (u : Finset I) (f : Finset I → ℝ) : Prop :=
  ∃ c : Finset I → ℝ, ∀ t ∈ u.powerset,
    f t = ∑ s ∈ u.powerset, if s ⊆ t ∧ s.card < u.card then c s else 0

theorem absent (u s : Finset I) (b : ℝ) (hs : s.card < u.card) :
    (∑ t ∈ u.powerset, (-1:ℝ)^t.card * (if s ⊆ t then b else 0)) = 0 := by
  obtain ⟨i, hi, h⟩ : ∃ i ∈ u, i ∉ s := by
    by_contra! hc
    exact (not_lt_of_ge (card_le_card (show u ⊆ s from fun i a => hc i a))) hs
  let g (t : Finset I) := (-1:ℝ)^t.card * (if s ⊆ t then b else 0)
  have pair (t : Finset I) (ht : t ∈ (u.erase i).powerset) : g (insert i t) = -g t := by
    have hn : i ∉ t := fun hm => not_mem_erase i u ((mem_powerset.mp ht) hm)
    have e : s ⊆ insert i t ↔ s ⊆ t := by
      refine ⟨?_, fun hs => hs.trans (subset_insert _ _)⟩
      intro sub j hj
      exact (mem_insert.mp (sub hj)).resolve_left (by rintro rfl; contradiction)
    simp only [g, card_insert_of_not_mem hn, e, pow_succ, mul_neg, mul_one, neg_mul]
  change ∑ t ∈ u.powerset, g t = 0
  rw [← insert_erase hi, sum_powerset_insert (not_mem_erase i u)]
  rw [sum_congr rfl pair, sum_neg_distrib, add_neg_cancel]

theorem alternating (u : Finset I) (f : Finset I → ℝ) (h : Low u f) :
    (∑ t ∈ u.powerset, (-1:ℝ)^t.card * f t) = 0 := by
  obtain ⟨c, rep⟩ := h
  calc
    _ = ∑ t ∈ u.powerset, ∑ s ∈ u.powerset,
          (-1:ℝ)^t.card * (if s ⊆ t ∧ s.card < u.card then c s else 0) := by
      exact sum_congr rfl fun t ht => by rw [rep t ht, mul_sum]
    _ = 0 := by
      rw [sum_comm]
      apply sum_eq_zero
      intro s _
      by_cases hs : s.card < u.card
      · simpa only [hs, and_true] using absent u s (c s) hs
      · simp [hs]

theorem propagate (r : X → ℕ) (W : ℕ) (f : X → ℝ)
    (band : ∀ x, r x ≤ W → f x = 0)
    (face : ∀ x, W < r x → ∃ (u : Finset I) (cube : Finset I → X),
      cube ∅ = x ∧ (∀ t ∈ u.powerset, t ≠ ∅ → r (cube t) < r x) ∧
      Low u (fun t => f (cube t))) : ∀ x, f x = 0 := by
  intro x
  generalize h : r x = n
  induction n using Nat.strong_induction_on generalizing x with
  | h n ih =>
    by_cases near : r x ≤ W
    · exact band x near
    obtain ⟨u, cube, at0, down, low⟩ := face x (by omega)
    have z := alternating u _ low
    rw [sum_eq_single (∅ : Finset I)] at z
    · simpa [at0] using z
    · intro t ht ne
      have sub := down t ht ne
      rw [h] at sub
      rw [ih _ sub (cube t) rfl, mul_zero]
    · simp

#print axioms absent
#print axioms alternating
#print axioms propagate
end SlackBand
