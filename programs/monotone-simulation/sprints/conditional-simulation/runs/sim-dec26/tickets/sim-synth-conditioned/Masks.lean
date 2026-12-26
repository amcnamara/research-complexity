import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Conditioned
open Finset

variable {α : Type} [DecidableEq α]

/-- A paid proof demanding enough different completed pairs can coexist
    with at most one mask of the specified size. -/
theorem maskIdentity (univ seen mask : Finset α)
    (partialInput : mask ⊆ univ) (paid : seen ⊆ univ)
    (price : univ.card - mask.card ≤ seen.card)
    (survives : Disjoint mask seen) : mask = univ \ seen := by
  have sub : mask ⊆ univ \ seen := by
    intro x hx
    exact mem_sdiff.mpr ⟨partialInput hx, disjoint_left.mp survives hx⟩
  apply eq_of_subset_of_card_le sub
  rw [card_sdiff paid]
  omega

omit [DecidableEq α] in
/-- If all atom masses have an upper bound then a heavy level
    needs many different words. Within a factor-two level,
    uniform coverage transfers to the original law. -/
theorem level (s hits : Finset α) (p : α → ℝ) (low cap mass frac : ℝ)
    (sub : hits ⊆ s)
    (pos : 0 ≤ low) (rate : 0 ≤ frac)
    (bounded : ∀ i ∈ s, low ≤ p i ∧ p i ≤ 2*low ∧ p i ≤ cap)
    (heavy : mass ≤ ∑ i ∈ s, p i)
    (test : frac * s.card ≤ (hits.card : ℝ)) :
    mass ≤ s.card * cap ∧ frac * mass ≤ 2 * ∑ i ∈ hits, p i := by
  have upper : ∀ c : ℝ, (∀ i ∈ s, p i ≤ c) → mass ≤ s.card * c := by
    intro c h
    apply heavy.trans
    simpa using (sum_le_sum h : ∑ i ∈ s, p i ≤ ∑ _i ∈ s, c)
  have lower : (hits.card : ℝ) * low ≤ ∑ i ∈ hits, p i := by
    have h : ∀ i ∈ hits, low ≤ p i := fun i hi => (bounded i (sub hi)).1
    simpa using (sum_le_sum h : ∑ _i ∈ hits, low ≤ ∑ i ∈ hits, p i)
  refine ⟨upper cap (fun i hi => (bounded i hi).2.2), ?_⟩
  have h := upper (2*low) (fun i hi => (bounded i hi).2.1)
  nlinarith only [lower, mul_le_mul_of_nonneg_right test pos,
    mul_le_mul_of_nonneg_left h rate]

#print axioms maskIdentity
#print axioms level
end Conditioned
