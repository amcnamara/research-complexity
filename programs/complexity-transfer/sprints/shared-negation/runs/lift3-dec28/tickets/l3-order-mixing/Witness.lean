import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Basic

namespace OrderMixing

open Finset

theorem smallSurplus {u r inc d : ℕ} (step : u < r ∧ r ≤ u + inc)
    (narrow : inc < 2 * d) : u + inc - r < d ∨ r - 1 - u < d := by
  omega

variable {I : Type} [Fintype I]

/-- A certificate leaves less than d unused in total. At each marked
block the occupied counts avoid the next d-1 positions above its base.
Hence the threshold vector on the marked blocks is determined. -/
theorem colorFixed [DecidableEq I] (base avail take : I → ℕ) (red : Finset I) (d : ℕ)
    (gap : ∀ i ∈ red, avail i ≤ base i ∨ base i + d ≤ avail i)
    (valid : ∀ i, take i ≤ avail i)
    (small : (∑ i, avail i) - (∑ i, take i) < d) :
    red.filter (fun i => base i < take i) = red.filter (fun i => base i < avail i) := by
  have eq : ∑ i, (take i + (avail i - take i)) = ∑ i, avail i := by
    exact sum_congr rfl fun i _ => Nat.add_sub_of_le (valid i)
  rw [sum_add_distrib] at eq
  apply filter_congr
  intro i hi
  have single := single_le_sum (f := fun i => avail i - take i)
    (fun _ _ => Nat.zero_le _) (mem_univ i)
  change avail i - take i ≤ ∑ x, (avail x - take x) at single
  have h := gap i hi
  have v := valid i
  omega

/-- An inhabited certificate layer with forced parity has a unique live
child. Complementing both bits gives the dual with a unique false child. -/
theorem uniqueChild {W : Type} (live : W → Prop) (parity : W → Bool)
    (has : ∃ w, live w) (b : Bool) (same : ∀ w, live w → parity w = b)
    (j : Bool) : (∃ w, live w ∧ parity w = j) ↔ j = b := by
  constructor
  · rintro ⟨w, hw, rfl⟩
    exact same w hw
  · intro e
    obtain ⟨w, hw⟩ := has
    exact ⟨w, hw, (same w hw).trans e.symm⟩

#print axioms smallSurplus
#print axioms colorFixed
#print axioms uniqueChild

end OrderMixing
