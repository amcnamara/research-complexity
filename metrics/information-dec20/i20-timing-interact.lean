import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Interactive
open Real

/-- Marginal relative entropy comparison, keeping zero cells. -/
theorem marginal {I : Type} [Fintype I] (x y : I → ℝ)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 < y i)
    (same : ∑ i, x i = ∑ i, y i) :
    0 ≤ ∑ i, x i * (log (x i) - log (y i)) := by
  have zero : (0 : ℝ) = ∑ i, (x i-y i) := by
    rw [Finset.sum_sub_distrib, same, sub_self]
  rw [zero]
  apply Finset.sum_le_sum
  intro i _
  rcases (hx i).eq_or_lt with h | h
  · rw [← h, zero_mul]
    linarith [hy i]
  have ratio := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos (hy i) h)) h.le
  rw [log_div (hy i).ne' h.ne', mul_sub, mul_sub, mul_div_cancel₀ _ h.ne'] at ratio
  linarith

/-- Given a transcript, the mutual information under any new law
is at most its KL to the original rectangular law on the positive support. -/
theorem rectangle {I J : Type} [Fintype I] [Fintype J]
    (p : I → J → ℝ) (r a : I → ℝ) (c b : J → ℝ)
    (hp : ∀ i j, 0 ≤ p i j)
    (hr : ∀ i, ∑ j, p i j = r i) (hc : ∀ j, ∑ i, p i j = c j)
    (ha : ∀ i, 0 < a i) (hb : ∀ j, 0 < b j)
    (ra : ∑ i, r i = ∑ i, a i) (cb : ∑ j, c j = ∑ j, b j) :
    (∑ i, ∑ j, p i j * (log (p i j)-log (r i)-log (c j))) ≤
    ∑ i, ∑ j, p i j * (log (p i j)-log (a i)-log (b j)) := by
  have r0 : ∀ i, 0 ≤ r i := fun i => by
    rw [← hr i]
    exact Finset.sum_nonneg fun j _ => hp i j
  have c0 : ∀ j, 0 ≤ c j := fun j => by
    rw [← hc j]
    exact Finset.sum_nonneg fun i _ => hp i j
  have left : 0 ≤ ∑ i, ∑ j, p i j * (log (r i)-log (a i)) := by
    simp_rw [← Finset.sum_mul, hr]
    exact marginal r a r0 ha ra
  have right : 0 ≤ ∑ i, ∑ j, p i j * (log (c j)-log (b j)) := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul, hc]
    exact marginal c b c0 hb cb
  apply sub_nonneg.mp
  convert add_nonneg left right using 1
  simp_rw [← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

#print axioms marginal
#print axioms rectangle
end Interactive
