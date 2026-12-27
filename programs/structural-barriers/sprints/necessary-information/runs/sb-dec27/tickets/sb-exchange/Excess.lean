import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith

/-! Cross intersections above the slice floor. All masses are rational.
The geometric reduction and the regular case use hand arguments. -/
namespace Excess
open Finset

/-- Charge all excess from heavy rows to the nonminimum columns.
Here x is zero off the heavy rows. E is the cross excess. u bounds
the expected excess per unit of nonminimum column mass, and v
prices the excess of column cardinality. -/
theorem charge {I J : Type} [Fintype I] [Fintype J]
    (x : I → ℚ) (y g : J → ℚ) (E : I → J → ℚ)
    (d u v e : ℚ) (hx : ∀ i, 0 ≤ x i) (hy : ∀ j, 0 ≤ y j)
    (rows : ∀ i, d ≤ ∑ j, y j * E i j)
    (cols : ∀ j, ∑ i, x i * E i j ≤ (u + v) * g j)
    (mass : ∑ j, y j * g j = e) :
    (∑ i, x i) * d ≤ (u + v) * e := by
  calc
    _ = ∑ i, x i * d := sum_mul _ _ _
    _ ≤ ∑ i, x i * ∑ j, y j * E i j :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (rows i) (hx i)
    _ = ∑ j, y j * ∑ i, x i * E i j := by
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => mul_left_comm _ _ _
    _ ≤ ∑ j, y j * ((u + v) * g j) :=
      sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (cols j) (hy j)
    _ = _ := by rw [← mass, mul_sum]; exact sum_congr rfl fun j _ => mul_left_comm _ _ _

/-- The threshold at which a minimum row must have excess against
a minimum column, and k-1 light occurrences cannot fill a label. -/
theorem threshold (k e : ℚ) (hk : 1 ≤ k)
    (small : (k * k + k + 1) * e < 1) :
    (k + 1) / 2 * e < (1 + k * e) / (2 * k + 2) ∧
    (k - 1) * ((1 + k * e) / (2 * k + 2)) + e < (k + e) / (2 * k + 2) := by
  have pos : 0 < 2 * k + 2 := by linarith
  constructor
  · rw [lt_div_iff₀ pos]
    linarith
  · rw [← mul_div_assoc, ← lt_sub_iff_add_lt', ← sub_div, lt_div_iff₀ pos]
    linarith

/-- A binding coordinate on at most 27 types cannot split its mass
between heavy minima H, light minima L and larger types B at this price.
The first three inequalities express the transfer from the other axis. -/
theorem control (H L B e : ℚ)
    (lo : 0 ≤ e) (hi : e ≤ 1 / 125)
    (fromY : H * (1 + 15 * e) ≤ (16 + 16 * e) * e)
    (total : H + L + B = 1) (large : B ≤ 1 / 125)
    (light : H = 0 → L ≤ 27 * (7 / 200))
    (split : 0 < H → L ≤ 25 * (7 / 200) ∨ L ≤ 26 * (1 / 32))
    (nonneg : 0 ≤ H) : False := by
  have cap : H ≤ 72 / 625 := by
    by_contra! bad
    nlinarith [mul_nonneg (sub_nonneg.mpr hi) lo, mul_nonneg (sub_nonneg.mpr bad.le) lo]
  rcases eq_or_lt_of_le nonneg with h | h
  · linarith [light h.symm]
  · rcases split h with a | a <;> linarith

#print axioms charge
#print axioms threshold
#print axioms control
end Excess
