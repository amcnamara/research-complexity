import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

namespace StrictLists

open Finset

/-- A mixture of bases bounds the total assigned mass on every chosen
    row set. Here mass is the scaled pair activity. -/
theorem mixture {I J : Type*} [Fintype J] (s : Finset I)
    (p : J → ℚ) (v : J → I → ℚ) (mass : I → ℚ) (r : ℚ)
    (hp : ∀ a, 0 ≤ p a) (h1 : ∑ a, p a = 1)
    (bound : ∀ i ∈ s, mass i ≤ ∑ a, p a * v a i)
    (basis : ∀ a, ∑ i ∈ s, v a i ≤ r) : ∑ i ∈ s, mass i ≤ r := by
  calc
    _ ≤ ∑ i ∈ s, ∑ a, p a * v a i := sum_le_sum bound
    _ = ∑ a, p a * ∑ i ∈ s, v a i := by simp_rw [mul_sum]; rw [sum_comm]
    _ ≤ ∑ a, p a * r := sum_le_sum fun a _ =>
      mul_le_mul_of_nonneg_left (basis a) (hp a)
    _ = r := by rw [← sum_mul, h1, one_mul]

/-- The shared extra row absorbs all downward rounding, keeping the
    total between two consecutive units at scale b. -/
theorem total (b d w g err : ℚ)
    (bp : 0 < b) (lo : d - b * err ≤ b * w) (hi : b * w ≤ d)
    (cover : err < g) (cap : b * g < 1) :
    d < b * (w + g) ∧ b * (w + g) < d + 1 := by
  have l := mul_lt_mul_of_pos_left cover bp
  constructor <;> linarith

/-- For every proper nonempty omitted set its rank fraction strictly
    exceeds its cost fraction, including the full-rank branch. -/
theorem omitted (d b W r w : ℚ)
    (dp : 0 < d) (wp : 0 < w) (rest : w < W)
    (lower : d < b * W)
    (pay : r = d ∨ b * w ≤ r) : d * w < r * W := by
  rcases pay with h | h
  · rw [h]
    exact mul_lt_mul_of_pos_left rest dp
  · have Wp := lt_trans wp rest
    calc
      _ < b * W * w := mul_lt_mul_of_pos_right lower wp
      _ = b * w * W := by rw [mul_right_comm]
      _ ≤ r * W := mul_le_mul_of_nonneg_right h Wp.le

/-- Exact reversal for the remaining sublist after paying the rank loss. -/
theorem remaining (d W r w : ℚ) (h : d * w < r * W) :
    (d - r) * W < d * (W - w) := by
  linarith

/-- A nonempty addition pays strictly more than its possible new rank.
    The denominator of a ratio need never be divided out. -/
theorem completion (D W extra old new pivots : ℚ)
    (kernel : old ≤ D * W)
    (quotient : new ≤ old + pivots)
    (charge : pivots < D * extra) :
    new < D * (W + extra) := by
  rw [mul_add]
  exact lt_of_le_of_lt quotient (add_lt_add_of_le_of_lt kernel charge)

#print axioms completion
#print axioms mixture
#print axioms total
#print axioms omitted
#print axioms remaining

end StrictLists
