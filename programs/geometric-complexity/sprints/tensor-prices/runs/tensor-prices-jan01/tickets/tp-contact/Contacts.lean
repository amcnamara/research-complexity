import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PriceContact
open Finset

/-- On an overlap the coefficient at a color is zero, or both lists
use exactly the same center. One global row therefore suffices. -/
theorem glue {I V : Type*} [Fintype I] (f g : I → V) (loss : V → ℝ)
    (u v : I → ℝ) (M : ℝ) (coords : ∀ i, u i = v i)
    (agree : ∀ i, u i ≠ 0 → f i = g i)
    (localPay : ∑ i, v i * loss (g i) = M) :
    ∑ i, u i * loss (f i) = M := by
  refine Eq.trans (sum_congr rfl ?_) localPay
  intro i _
  rw [← coords i]
  by_cases h : u i = 0
  · simp [h]
  · rw [agree i h]

/-- A sign fixed weakly on a cell extends a facet inequality from
an interior argument, given the segment through that argument. -/
theorem fixedSign (x y z t : ℝ) (seg : x = t*y + (1-t)*z)
    (tp : 0 < t) (ts : t ≤ 1) (xp : 0 ≤ x)
    (weak : (0 ≤ y ∧ 0 ≤ z) ∨ (y ≤ 0 ∧ z ≤ 0)) : 0 ≤ y := by
  rcases weak with h|h
  · exact h.1
  by_contra! hn
  have a := mul_neg_of_pos_of_neg tp hn
  have b := mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr ts) h.2
  linarith

/-- The support of a dominated atom meets at most one diagonal pair. -/
theorem pivot {I : Type*} [LinearOrder I] (u v : I → ℝ)
    (cross : ∀ i j, i < j → u i * v j = 0)
    (i j : I) (hi : u i * v i ≠ 0) (hj : u j * v j ≠ 0) : i = j := by
  have aux : ∀ a b, u a * v a ≠ 0 → u b * v b ≠ 0 → ¬ a < b := by
    intro a b ha hb lt
    rcases mul_eq_zero.mp (cross a b lt) with h|h
    · exact ha (by simp [h])
    · exact hb (by simp [h])
  exact le_antisymm (le_of_not_gt (aux j i hj hi)) (le_of_not_gt (aux i j hi hj))

/-- Even fractional weights and excess payment require the diagonal count.
'usage' can be the ratio of an atom to the true diagonal entry. -/
theorem bill {I A : Type*} [Fintype I] [Fintype A] (w : A → ℝ)
    (usage : A → I → ℝ) (pos : ∀ a, 0 ≤ w a)
    (cost : ∀ a, ∑ i, usage a i ≤ 1)
    (cover : ∀ i, 1 ≤ ∑ a, w a * usage a i) :
    (Fintype.card I : ℝ) ≤ ∑ a, w a := by
  calc
    _ = ∑ _i : I, (1:ℝ) := by simp
    _ ≤ ∑ i, ∑ a, w a * usage a i := sum_le_sum (fun i _ => cover i)
    _ = ∑ a, ∑ i, w a * usage a i := sum_comm
    _ ≤ _ := by
      refine sum_le_sum (fun a _ => ?_)
      rw [← mul_sum]
      exact mul_le_of_le_one_right (pos a) (cost a)

/-- Two-sided estimate for the error remaining after the shared terms. -/
theorem correction (m d t e : ℝ) (hm : 0 ≤ m)
    (he : 0 ≤ e) (below : -(e*t) ≤ m-d) (above : m-d ≤ e*t) :
    0 ≤ (m+t) - (d+(1-e)*t) ∧
    (m+t) - (d+(1-e)*t) ≤ (2*e)*(m+t) := by
  constructor
  · linarith
  · linarith [mul_nonneg he hm]

#print axioms glue
#print axioms fixedSign
#print axioms pivot
#print axioms bill
#print axioms correction

end PriceContact
