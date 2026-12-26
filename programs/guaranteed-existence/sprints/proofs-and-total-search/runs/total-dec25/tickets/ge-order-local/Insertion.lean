import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace OrderingInsertion

/-- The first k sorted sizes read backwards meet these k lower bounds
when no proper set passes (33). This is the product step of (39). -/
theorem sizeProduct (i : ℕ) (x : ℕ → ℕ) (k : ℕ)
    (failed : ∀ r < k, 2^(r+1) ≤ i*x r) :
    2^(k*(k+1)/2) ≤ i^k * ∏ r ∈ range k, x r := by
  induction k with
  | zero => simp
  | succ k ih =>
    have prev := ih (fun r hr => failed r (by omega))
    have e : (k+1)*(k+1+1)/2 = k*(k+1)/2+(k+1) := by
      rw [show (k+1)*(k+1+1) = k*(k+1)+2*(k+1) by ring]
      omega
    rw [e, pow_add, pow_succ i, prod_range_succ]
    apply (Nat.mul_le_mul prev (failed k (by omega))).trans
    exact le_of_eq (by ring)

/-- The two possible old coefficients after merging a unit coordinate
satisfy (37) times the original product, since merging does not decrease it.
The new coefficient at a failed tuple is zero. -/
theorem mergeCost (p u v b r left right : ℝ)
    (comp : b ≤ r*p) (hr : 0 ≤ r) (hp : 0 ≤ p)
    (hl : p*|left| ≤ u) (hs : p*|right| ≤ v) :
    b*|0-left+right| ≤ r*(u+v) := by
  have h : |0-left+right| ≤ |left|+|right| := by
    simpa using abs_add_le (-left) right
  calc
    _ ≤ r*p*|0-left+right| := mul_le_mul_of_nonneg_right comp (abs_nonneg _)
    _ ≤ r*(p*(|left|+|right|)) := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h hp) hr
    _ ≤ _ := mul_le_mul_of_nonneg_left (by rw [mul_add]; exact add_le_add hl hs) hr

/-- For the chosen step r, renumber the allowed slots from zero.
old j is the left merge in slot j. The terminal right merge is zero.
This is the pointwise step of (41), before expanding profiles. -/
theorem insertionSum (count : ℕ) (new old : ℕ → ℝ) (bound : ℝ)
    (last : old count = 0)
    (errors : ∀ j < count, |new j - old j + old (j+1)| ≤ bound) :
    |(∑ j ∈ range count, new j) - old 0| ≤ (count : ℝ)*bound := by
  have eq : (∑ j ∈ range count, new j) - old 0 =
      ∑ j ∈ range count, (new j - (old j - old (j+1))) := by
    rw [sum_sub_distrib, sum_range_sub', last, sub_zero]
  rw [eq]
  apply (abs_sum_le_sum_abs _ _).trans
  have h := sum_le_card_nsmul (range count)
    (fun j => |new j - (old j - old (j+1))|) bound (by
      intro j hj
      change |new j - (old j - old (j+1))| ≤ bound
      rw [show new j - (old j - old (j+1)) = new j - old j + old (j+1) by ring]
      exact errors j (mem_range.mp hj))
  simpa using h

/-- A single signed distribution on every column, including negative
coefficients. This inequality turns the final peak into a mass bound. -/
theorem dualBound {T : Type*} (s : Finset T) (c response : T → ℝ) (peak : ℝ)
    (sumOne : ∑ j ∈ s, c j * response j = 1)
    (bounded : ∀ j ∈ s, |response j| ≤ peak) :
    1 ≤ (∑ j ∈ s, |c j|) * peak := by
  rw [sum_mul]
  calc
    (1 : ℝ) = |∑ j ∈ s, c j * response j| := by rw [sumOne, abs_one]
    _ ≤ _ := (abs_sum_le_sum_abs _ _).trans (sum_le_sum (by
      intro j hj
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (bounded j hj) (abs_nonneg _)))

#print axioms sizeProduct
#print axioms mergeCost
#print axioms insertionSum
#print axioms dualBound
end OrderingInsertion
