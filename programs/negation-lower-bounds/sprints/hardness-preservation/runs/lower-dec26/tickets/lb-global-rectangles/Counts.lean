import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace HallCounts

theorem gain (a b : ℝ) : (1 - max a b) - min a b = (1-b) - a := by
  rcases le_total a b with h | h
  · rw [max_eq_right h, min_eq_left h]
  · rw [max_eq_left h, min_eq_right h]
    linarith

/-- H is the entropy at the rarer sign, z is any nonnegative allowance
    for a discarded tail, and Y,Z are the fixed orbit counts. -/
theorem aggregate {I : Type} [Fintype I] (a b H z : I → ℝ) (w L Y Z : ℝ)
    (w0 : 0 ≤ w) (w1 : w ≤ 1/4)
    (nonneg : 0 ≤ L)
    (lower : L ≤ ∑ i, H i)
    (tail : ∑ i, z i ≤ L/4)
    (price : ∀ i, H i ≤ w * (1 - max (a i) (b i)) + z i)
    (small : ∀ i, min (a i) (b i) ≤ H i)
    (yes : Y ≤ ∑ i, a i)
    (no : (∑ i, (1 - b i)) ≤ Z) :
    L/2 ≤ w * (Z-Y) := by
  have per : ∀ i, (1-w) * H i ≤ w * ((1 - b i) - a i) + z i := by
    intro i
    rw [← gain]
    linarith [price i, mul_le_mul_of_nonneg_left (small i) w0]
  have total := Finset.sum_le_sum (s := Finset.univ) (fun i _ => per i)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
      Finset.sum_sub_distrib] at total
  have g := mul_le_mul_of_nonneg_left (sub_le_sub no yes) w0
  have h := mul_le_mul_of_nonneg_left lower (show 0 ≤ 1-w by linarith)
  linarith [mul_le_mul_of_nonneg_right w1 nonneg]

#print axioms gain
#print axioms aggregate
end HallCounts
