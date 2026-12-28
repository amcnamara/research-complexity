import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite cost inequalities for monotone panels.
The sampling law, covariance identity, support sizes and concentration
are supplied by the hand argument. A is N+1-t, P is p(1-p).
-/
namespace PanelCost
open Finset

theorem slope (N A P t d : ℚ)
    (hn : 0 < N) (ha : N ≤ 2 * A) (hp : 1 / 8 ≤ P)
    (hcs : 4 * N * (A * P * d)^2 ≤ t * A * P) :
    N^2 * d^2 ≤ 4 * t := by
  have hA : 0 < A := by linarith
  have hP : 0 < P := by linarith
  have hc : N ≤ 16 * (A * P) := by
    linarith [mul_le_mul_of_nonneg_left hp hA.le]
  apply le_of_mul_le_mul_right _ (mul_pos hA hP)
  have hx := mul_le_mul_of_nonneg_right hc
    (mul_nonneg (mul_nonneg hn.le (sq_nonneg d)) (mul_pos hA hP).le)
  linarith

theorem interval (δ sep loss tail high small : ℚ)
    (hsep : δ ≤ sep) (hl : loss ≤ δ / 4)
    (ht : tail ≤ δ / 4) (hs : small ≤ δ / 4)
    (hb : sep ≤ loss + tail + high + small) :
    δ / 4 ≤ high := by linarith

theorem charge {ι κ : Type*} [Fintype ι] [Fintype κ]
    (j : ι → κ → ℚ) (large : ι → ℚ) (q δ : ℚ)
    (cols : q * δ / 8 ≤ ∑ k, ∑ i, j i k)
    (rows : ∀ i, ∑ k, j i k ≤ large i) :
    q * δ / 8 ≤ ∑ i, large i := by
  rw [sum_comm] at cols
  exact cols.trans (sum_le_sum (fun i _ => rows i))

theorem leaves (q δ mass cost : ℚ)
    (hm : q * δ / 8 ≤ mass)
    (hc : mass * (δ * q / 8)^2 ≤ cost) :
    δ^3 * q^3 / 512 ≤ cost := by
  have ht := mul_le_mul_of_nonneg_right hm (sq_nonneg (δ * q / 8))
  linarith

#print axioms slope
#print axioms interval
#print axioms charge
#print axioms leaves
end PanelCost
