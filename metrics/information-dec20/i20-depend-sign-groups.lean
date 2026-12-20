import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace CountShift
open Finset

/-- Weighted counting of boundedly many edits in both directions. -/
theorem transport {X Y : Type} [Fintype X] [Fintype Y]
    (a : X → ℝ) (b : Y → ℝ) (counts : X → Y → ℝ)
    (lower upper c : ℝ)
    (ha : ∀ x, 0 ≤ a x) (hb : ∀ y, 0 ≤ b y) (hc : 0 ≤ c)
    (hn : ∀ x y, 0 ≤ counts x y)
    (outgoing : ∀ x, lower ≤ ∑ y, counts x y)
    (incoming : ∀ y, ∑ x, counts x y ≤ upper)
    (edge : ∀ x y, 0 < counts x y → a x ≤ c * b y) :
    lower * ∑ x, a x ≤ upper * (c * ∑ y, b y) := by
  calc
    _ ≤ ∑ x, ∑ y, counts x y * a x := by
      rw [mul_sum]
      refine sum_le_sum fun x _ => ?_
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (outgoing x) (ha x)
    _ ≤ ∑ x, ∑ y, counts x y * (c*b y) := by
      refine sum_le_sum fun x _ => sum_le_sum fun y _ => ?_
      rcases (hn x y).eq_or_lt with h | h
      · rw [← h, zero_mul, zero_mul]
      · exact mul_le_mul_of_nonneg_left (edge x y h) h.le
    _ ≤ _ := by
      rw [sum_comm, mul_sum, mul_sum]
      refine sum_le_sum fun y _ => ?_
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (incoming y) (mul_nonneg hc (hb y))

/-- Unbiased sampling from all shifted weights with optional zero total. -/
theorem sample {I : Type} [Fintype I] (w p f : I → ℝ) (s : ℝ)
    (normal : ∀ i, s * p i = w i) :
    s * (∑ i, p i * f i) = ∑ i, w i * f i := by
  rw [mul_sum]
  exact sum_congr rfl fun i _ => by rw [← mul_assoc, normal i]

/-- Elementary transport on a count group. -/
theorem invariant {G : Type} [AddCommGroup G] (x d z : G) :
    x + d - (z + d) = x - z := by
  rw [add_sub_add_right_eq_sub]

#print axioms transport
#print axioms sample
#print axioms invariant
end CountShift
