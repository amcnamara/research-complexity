import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace OrderBlock

/-- A preceding triple avoids all outsiders tested by an outgoing refinement. -/
theorem avoid (S : Finset (Fin 9)) :
    (2 : ℝ) ^ S.card * (((Sᶜ.powersetCard 3).card : ℝ) / 84 + 1/128) ≥ 1 := by
  rw [Finset.card_powersetCard, Finset.card_compl, Fintype.card_fin]
  have h := Finset.card_le_univ S
  rw [Fintype.card_fin] at h
  generalize S.card = s at *
  interval_cases s <;> norm_num [Nat.choose]

/-- p and q are probabilities for a leading cycle, r for a second cycle.
    u includes the factor 4 and the restriction to tournaments without a minimum. -/
theorem load (p q r u : ℝ)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hqr : q + r ≤ 2) (hu : 0 ≤ u)
    (shape : (p ≤ 1/2 ∧ u ≤ 1/4) ∨
        (p = 1 ∧ q = 1 ∧ ∃ S : Finset (Fin 9),
          r = ((Sᶜ.powersetCard 3).card : ℝ) / 84 ∧ 2 * (2:ℝ)^S.card * u ≤ 1)) :
    |(3/2 - 1/256) * p - (q+r)/2 + u| ≤ 1 := by
  rw [abs_le]
  constructor
  · linarith
  · rcases shape with ⟨_, _⟩ | ⟨_, _, S, rfl, hs⟩
    · linarith
    · have ha := avoid S
      have hb : 2 * u ≤ ((Sᶜ.powersetCard 3).card : ℝ) / 84 + 1/128 := by
        apply le_of_mul_le_mul_left _ (show 0 < (2:ℝ)^S.card by positivity)
        linarith only [ha, hs]
      linarith

/-- Averaging over placements: a fixed anchor is inside the block with mass 1/scale. -/
theorem lift {ι : Type*} (I : Finset ι) (w v : ι → ℝ) (scale : ℝ)
    (h : ∀ i ∈ I, |v i| ≤ w i) (hs : 0 ≤ scale) (hw : scale * ∑ i ∈ I, w i = 1) :
    |scale * ∑ i ∈ I, v i| ≤ 1 := by
  rw [abs_mul, abs_of_nonneg hs, ← hw]
  exact mul_le_mul_of_nonneg_left
    ((Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum h)) hs

theorem total :
    (440 : ℝ) * (3/2 - 1/256 - 1/2) + 4 * (1 - 12 / 2^11) = 440 + 289/128 := by
  norm_num

#print axioms avoid
#print axioms load
#print axioms lift
#print axioms total
end OrderBlock
