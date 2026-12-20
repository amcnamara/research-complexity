import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Conditional contraction of classical root affinity.
The next output alphabet may be a whole block. Both kernels may
depend on the history. The gap is needed only on shared support. -/
noncomputable section
namespace IntervalReview
open Finset Real

variable {X H : Type} [Fintype X] [Fintype H]

private theorem scalar (a b d : ℝ) :
    2 * (a * b) + d * |a^2 - b^2| ≤ (1 + d^2 / 2) * (a^2 + b^2) := by
  rcases le_total 0 (a^2 - b^2) with h | h
  · rw [abs_of_nonneg h]
    linarith only [sq_nonneg (2*(a-b) - d*(a+b)), sq_nonneg (d*(a-b))]
  · rw [abs_of_nonpos h]
    linarith only [sq_nonneg (2*(a-b) + d*(a+b)), sq_nonneg (d*(a-b))]

theorem affinity (p q : X → ℝ) (d : ℝ) (hd : 0 ≤ d)
    (hp : ∀ x, 0 ≤ p x) (hq : ∀ x, 0 ≤ q x)
    (sp : ∑ x, p x = 1) (sq : ∑ x, q x = 1)
    (gap : 2*d ≤ ∑ x, |p x - q x|) :
    ∑ x, √(p x) * √(q x) ≤ 1 - d^2/2 := by
  have atom (x : X) :
      2 * (√(p x) * √(q x)) + d * |p x - q x| ≤
      (1 + d^2 / 2) * (p x + q x) := by
    simpa only [Real.sq_sqrt (hp x), Real.sq_sqrt (hq x)] using
      scalar (√(p x)) (√(q x)) d
  have total := sum_le_sum (s := univ) fun x _ => atom x
  simp only [sum_add_distrib, ← mul_sum, sp, sq] at total
  linarith only [total, mul_le_mul_of_nonneg_left gap hd]

theorem extend (p q : H → ℝ) (u v : H → X → ℝ) (d : ℝ) (hd : 0 ≤ d)
    (hp : ∀ h, 0 ≤ p h) (hq : ∀ h, 0 ≤ q h)
    (hu : ∀ h x, 0 ≤ u h x) (hv : ∀ h x, 0 ≤ v h x)
    (su : ∀ h, ∑ x, u h x = 1) (sv : ∀ h, ∑ x, v h x = 1)
    (gap : ∀ h, 0 < p h → 0 < q h → 2*d ≤ ∑ x, |u h x - v h x|) :
    (∑ h, ∑ x, √(p h * u h x) * √(q h * v h x)) ≤
      (1 - d^2/2) * ∑ h, √(p h) * √(q h) := by
  rw [mul_sum]
  refine sum_le_sum fun h _ => ?_
  rcases (hp h).eq_or_lt with hz | pos
  · simp [← hz]
  rcases (hq h).eq_or_lt with hz | pos'
  · simp [← hz]
  calc
    _ = (∑ x, √(u h x) * √(v h x)) * (√(p h) * √(q h)) := by
      rw [sum_mul]
      apply sum_congr rfl
      intro x _
      rw [Real.sqrt_mul (hp h), Real.sqrt_mul (hq h)]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_right
      (affinity _ _ d hd (hu h) (hv h) (su h) (sv h) (gap h pos pos'))
      (mul_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))

#print axioms IntervalReview.affinity
#print axioms IntervalReview.extend
end IntervalReview
