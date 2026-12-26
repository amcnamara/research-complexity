import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max

namespace TerminalMass
open Finset

variable {I J Y : Type}

/-- A lift may be very rarely successful. If half its marks survive whenever
    successful, the loss is relative to successes alone. 'wins' is 0 or 1 in
    the application, and may be any natural number here. -/
theorem relative (D : Finset J) (L : Finset Y)
    (wins : Y → ℕ) (p kept : J → Y → ℕ) (accept : J → ℕ)
    (localLoss : ∀ y ∈ L, ∑ j ∈ D, p j y ≤ 2 * ∑ j ∈ D, kept j y)
    (hit : ∀ j ∈ D, ∑ y ∈ L, wins y * kept j y ≤ accept j) :
    ∑ j ∈ D, ∑ y ∈ L, wins y * p j y ≤ 2 * ∑ j ∈ D, accept j := by
  rw [sum_comm]
  calc
    _ ≤ ∑ y ∈ L, 2 * ∑ j ∈ D, wins y * kept j y := by
      apply sum_le_sum
      intro y hy
      rw [← mul_sum, ← mul_sum, mul_left_comm]
      exact Nat.mul_le_mul_left _ (localLoss y hy)
    _ = 2 * ∑ j ∈ D, ∑ y ∈ L, wins y * kept j y := by
      rw [← mul_sum, sum_comm]
    _ ≤ _ := Nat.mul_le_mul_left _ (sum_le_sum hit)

/-- Extract one fixed projection from the conditional per-word bounds.
    No independence across old inputs is required. -/
theorem extract (U : Finset I) (D : Finset J) (nonempty : D.Nonempty)
    (success accept : I → J → ℕ) (k : ℕ)
    (mass : U.card * D.card ≤ k * ∑ i ∈ U, ∑ j ∈ D, success i j)
    (loss : ∀ i ∈ U, ∑ j ∈ D, success i j ≤ 2 * ∑ j ∈ D, accept i j) :
    ∃ j ∈ D, U.card ≤ k * (2 * ∑ i ∈ U, accept i j) := by
  obtain ⟨j, hj, maxj⟩ := exists_max_image D (fun t => ∑ i ∈ U, accept i t) nonempty
  refine ⟨j, hj, Nat.le_of_mul_le_mul_right ?_ (card_pos.mpr nonempty)⟩
  have best : ∑ t ∈ D, ∑ i ∈ U, accept i t ≤
      ∑ _t ∈ D, ∑ i ∈ U, accept i j := sum_le_sum maxj
  apply mass.trans
  rw [Nat.mul_assoc, Nat.mul_assoc]
  apply Nat.mul_le_mul_left
  apply (sum_le_sum loss).trans
  rw [← mul_sum, sum_comm]
  apply Nat.mul_le_mul_left
  simpa [sum_const, Nat.nsmul_eq_mul, Nat.mul_comm] using best

#print axioms relative
#print axioms extract

end TerminalMass
