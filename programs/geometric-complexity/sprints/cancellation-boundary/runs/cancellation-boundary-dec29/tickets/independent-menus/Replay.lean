import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Recorded tag positions and log likelihood on one fixed history.
    Coefficients below include the signal amplitude. -/
namespace LabelReplay
open Finset

variable {E : Type*}

/-- Knowing the remaining signals and the tag slots recovers both the erased
    coordinates and the starting set on every compatible transcript. -/
theorem recover [DecidableEq E] (slot : ℕ → E) (record : Finset ℕ) (start erased : Finset E)
    (sub : erased ⊆ start) (readout : record.image slot = erased) :
    (start \ erased) ∪ record.image slot = start := by
  rw [readout, sdiff_union_of_subset sub]

def saved (v : ℕ → E → ℝ) (tag : E → ℕ) (j : ℕ) (e : E) : ℝ :=
  if j < tag e then v j e else 0

def restored (v : ℕ → E → ℝ) (tag : E → ℕ) (j : ℕ) (e : E) : ℝ :=
  if tag e ≤ j then v j e else 0

/-- Reinsert at the tagging step, before the current answer. -/
theorem missing (v : ℕ → E → ℝ) (tag : E → ℕ) (j : ℕ) (erased : Finset E) :
    (∑ e ∈ erased, v j e) - (∑ e ∈ erased, restored v tag j e) =
      ∑ e ∈ erased, saved v tag j e := by
  rw [← sum_sub_distrib]
  refine sum_congr rfl fun e _ => ?_
  by_cases h : j < tag e
  · simp [saved, restored, h, Nat.not_le_of_lt h]
  · simp [saved, restored, h, Nat.le_of_not_lt h]

/-- Twice the log likelihood ratio of the two Gaussian histories.
    The energy bound concerns the simultaneous vector sum, so mixed
    terms of the different restored signals are retained. -/
theorem likelihood (v : ℕ → E → ℝ) (tag : E → ℕ)
    (truth replay obs : ℕ → ℝ) (steps : Finset ℕ) (erased : Finset E)
    (difference : ∀ j ∈ steps, truth j - replay j =
        (∑ e ∈ erased, v j e) - (∑ e ∈ erased, restored v tag j e))
    (noise : ∀ e ∈ erased, (∑ j ∈ steps, saved v tag j e * (obs j - truth j)) ≤ 8)
    (energy : (∑ j ∈ steps, (∑ e ∈ erased, saved v tag j e)^2) ≤
        4 * (erased.card : ℝ)) :
    (∑ j ∈ steps, ((obs j - replay j)^2 - (obs j - truth j)^2)) ≤
      20 * (erased.card : ℝ) := by
  have lin : (∑ j ∈ steps, (∑ e ∈ erased, saved v tag j e) * (obs j - truth j)) ≤
      (erased.card : ℝ) * 8 := by
    simp only [sum_mul]
    rw [sum_comm]
    have h := sum_le_sum noise
    simpa [nsmul_eq_mul] using h
  have eq : (∑ j ∈ steps, ((obs j - replay j)^2 - (obs j - truth j)^2)) =
      2 * (∑ j ∈ steps, (∑ e ∈ erased, saved v tag j e) * (obs j - truth j)) +
      (∑ j ∈ steps, (∑ e ∈ erased, saved v tag j e)^2) := by
    rw [mul_sum, ← sum_add_distrib]
    refine sum_congr rfl fun j hj => ?_
    rw [← missing v tag j erased, ← difference j hj]
    ring
  linarith only [eq, lin, energy]

#print axioms recover
#print axioms missing
#print axioms likelihood
end LabelReplay
