import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace GramReview

/-- x are the resolvent eigenvalues at the current barrier, y after it
decreases by d. The ratio of traces then controls the needed trace drop. -/
theorem ratio {I : Type*} [Fintype I] (x y : I → ℝ) (d : ℝ)
    (hx : ∀ i, 0 ≤ x i) (hd : 0 ≤ d)
    (move : ∀ i, y i = x i * (1+d*y i)) :
    (∑ i, y i*x i)*(∑ i, y i) ≤ (∑ i, (y i)^2)*(∑ i, x i) := by
  have one (i j : I) : (y i*x i)*y j + y i*(y j*x j) ≤
      (y i)^2*x j + x i*(y j)^2 := by
    have key : y i*x j-y j*x i = d*x i*x j*(y i-y j) := by
      linarith only [congrArg (fun t => t*x j) (move i),
        congrArg (fun t => t*x i) (move j)]
    have pos := mul_nonneg (mul_nonneg (mul_nonneg hd (hx i)) (hx j))
      (sq_nonneg (y i-y j))
    linarith only [pos, congrArg (fun t => t*(y i-y j)) key]
  have total := sum_le_sum (s := univ) fun i _ =>
    sum_le_sum (s := univ) fun j _ => one i j
  simp only [sum_add_distrib, ← mul_sum, ← sum_mul] at total
  linarith

/-- F at stage j divided by its scale is f j. The last term represents
all terminal deletions. The sum drops even when there are empty stages. -/
theorem scales (f c : ℕ → ℝ) (s : ℕ) (zero : f s = 0) (pos : 0 ≤ f 0)
    (drop : ∀ j < s, f j - f (j+1)/2 ≤ c j) :
    ∑ j ∈ range s, f j ≤ 2 * ∑ j ∈ range s, c j := by
  have localDrop (j : ℕ) (hj : j ∈ range s) :
      f j ≤ 2*c j + (f (j+1)-f j) := by
    linarith only [drop j (mem_range.mp hj)]
  have h := sum_le_sum localDrop
  rw [sum_add_distrib, ← mul_sum, sum_range_sub, zero] at h
  linarith

#print axioms ratio
#print axioms scales
end GramReview
