import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

namespace Cutoff
open Finset

/-- The oscillation test on the gradient, with no requirement on the
    lower end of the gradient outside the reference support. -/
theorem firstOrder {A : Type} [Fintype A] (q v g : A → ℝ) (a e : ℝ)
    (hq : ∀ i, 0 ≤ q i) (hv : ∀ i, 0 ≤ v i)
    (nq : ∑ i, q i = 1) (nv : ∑ i, v i = 1)
    (up : ∀ i, g i ≤ a + e) (lo : ∀ i, 0 < v i → a ≤ g i) :
    (∑ i, (q i - v i) * g i) ≤ e := by
  have h₁ : ∑ i, q i * g i ≤ ∑ i, q i * (a + e) :=
    sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (up i) (hq i)
  have h₂ : ∑ i, v i * a ≤ ∑ i, v i * g i := by
    refine sum_le_sum fun i _ => ?_
    rcases (hv i).eq_or_lt with h | h
    · simp [← h]
    exact mul_le_mul_of_nonneg_left (lo i h) (hv i)
  rw [← sum_mul, nq, one_mul] at h₁
  rw [← sum_mul, nv, one_mul] at h₂
  simp only [sub_mul, sum_sub_distrib]
  linarith

/-- Converting the joint charge in cr-rate/history (2) to a bound
    for the exact marginal entropy score. The residual table term t
    may contain information revealed only by the future masks. -/
theorem pay (J table leak mask cond t H h cost I price : ℝ)
    (chain : J ≥ table + 2*I - leak)
    (split : leak - table = mask - cond - t)
    (future : 0 ≤ t) (past : I = H - h)
    (upper : mask ≤ 2*price*cost) (lower : 2*price*h ≤ cond) :
    J/2 ≥ price*(H-cost)+(1-price)*I := by
  rw [past] at chain ⊢
  linarith only [chain, split, future, upper, lower]

/-- The three previous bits encode the five allowed current letters
    without any unobserved auxiliary. Here w is the third previous bit. -/
theorem code (x y z w : Fin 2)
    (h : let k : ℤ := (x.val : ℤ) + y.val + z.val - 3*(w.val : ℤ)
         k*(k-1) = 0) :
    (x.val + y.val + z.val ≠ 2) ∧
    ((w.val : ℤ), (x.val : ℤ)+z.val-w.val, (y.val : ℤ)+z.val-w.val) ∈
      ({(0,0,0), (0,1,0), (0,0,1), (0,1,1), (1,1,1)} : Finset (ℤ × ℤ × ℤ)) := by
  fin_cases x <;> fin_cases y <;> fin_cases z <;> fin_cases w <;> norm_num at *

#print axioms firstOrder
#print axioms pay
#print axioms code
end Cutoff
