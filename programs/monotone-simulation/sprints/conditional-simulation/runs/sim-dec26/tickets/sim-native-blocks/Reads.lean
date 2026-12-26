import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SummaryUses
open Finset
variable {ι : Type*}

/-- Exponents for the long-list count, small-group tail, and
coarsened product. All three gains use the same slack. -/
theorem exponents {a : ℝ} (na : 0 ≤ a) (ha : a < 1 / 6) :
    let d := (1 / 2 - 3 * a) / 8
    let t := a + d
    let s := 2 * t + 4 * d
    0 < d ∧ d < s ∧ s < 1 / 2 - t ∧ 1 / 2 - t - s = d ∧
    1 + a - (1 / 2 + t) = 1 / 2 - d ∧
    (1 / 2 + t) + (1 - s) / 2 = 1 - 2 * d := by
  dsimp
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  exact ⟨by ring, by ring, by ring⟩

/-- Summing expected changes of inner answers within independent parts. -/
theorem inner_sum (S : Finset ι) (z uses : ι → ℝ) {root total : ℝ}
    (nr : 0 ≤ root)
    (parts : ∀ i ∈ S, z i ≤ uses i * root)
    (budget : ∑ i ∈ S, uses i ≤ total) :
    ∑ i ∈ S, z i ≤ total * root := by
  have h := sum_le_sum parts
  rw [← sum_mul] at h
  exact h.trans (mul_le_mul_of_nonneg_right budget nr)

/-- Keep the original count r when a restriction might have removed
some of the simultaneous pivots. m bounds the small-group survivors. -/
theorem surviving (S : Finset ι) (r m : ι → ℝ) {limit cap P : ℝ}
    (nc : 0 ≤ cap) (nl : 0 ≤ limit)
    (many : ∀ i ∈ S, limit ≤ r i)
    (few : ∀ i ∈ S, m i ≤ cap)
    (mass : ∑ i ∈ S, r i ≤ 2 * P) :
    limit * ∑ i ∈ S, m i ≤ 2 * P * cap := by
  have step : ∀ i ∈ S, limit * m i ≤ r i * cap := by
    intro i hi
    exact (mul_le_mul_of_nonneg_left (few i hi) nl).trans
      (mul_le_mul_of_nonneg_right (many i hi) nc)
  have h := sum_le_sum step
  rw [← mul_sum, ← sum_mul] at h
  exact h.trans (mul_le_mul_of_nonneg_right mass nc)

#print axioms exponents
#print axioms inner_sum
#print axioms surviving
end SummaryUses
