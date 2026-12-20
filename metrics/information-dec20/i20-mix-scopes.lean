import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace ScopeMix
variable {I S : Type*} [Fintype I] [Fintype S]

/-- W s is the edge matrix restricted to pairs of responses sharing
Walsh mode s. The row norm budget applies separately in each mode. -/
theorem shared (W : S → I → I → ℝ) (f : I → S → ℝ) (r : I → ℝ) (D : ℝ)
    (hD : 0 ≤ D) (hr : ∀ i, 0 ≤ r i)
    (sym : ∀ s i j, W s i j = W s j i)
    (cap : ∀ s i, ∑ j, |W s i j| ≤ D * r i)
    (energy : ∀ i, ∑ s, f i s ^ 2 ≤ 1) :
    -(D * ∑ i, r i) ≤ ∑ s, ∑ i, ∑ j, W s i j * f i s * f j s := by
  have localBound (s : S) (i j : I) :
      -( |W s i j| * f i s ^ 2) - |W s j i| * f j s ^ 2 ≤
        2 * (W s i j * f i s * f j s) := by
    rw [sym s j i]
    rcases le_total 0 (W s i j) with h | h
    · rw [abs_of_nonneg h]
      nlinarith [mul_nonneg h (sq_nonneg (f i s + f j s))]
    · rw [abs_of_nonpos h]
      nlinarith [mul_nonneg (neg_nonneg.mpr h) (sq_nonneg (f i s - f j s))]
  have one (s : S) : (∑ i, ∑ j, |W s i j| * f i s ^ 2)
      ≤ ∑ i, D * r i * f i s ^ 2 := by
    refine sum_le_sum fun i _ => ?_
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (cap s i) (sq_nonneg _)
  have per (s : S) : -(∑ i, D * r i * f i s ^ 2) ≤
      ∑ i, ∑ j, W s i j * f i s * f j s := by
    have h := sum_le_sum (s := univ) fun i _ =>
      sum_le_sum (s := univ) fun j _ => localBound s i j
    simp only [sum_sub_distrib, sum_neg_distrib, ← mul_sum] at h
    rw [sum_comm (f := fun i j => |W s j i| * f j s ^ 2)] at h
    linarith [one s]
  refine le_trans ?_ (sum_le_sum fun s _ => per s)
  rw [sum_neg_distrib, neg_le_neg_iff, sum_comm, mul_sum]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_sum]
  exact mul_le_of_le_one_right (mul_nonneg hD (hr i)) (energy i)

#print axioms shared
end ScopeMix
