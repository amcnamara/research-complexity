import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AnonymousCheck
open Finset

/-- Overlap r is a sufficient statistic for the second moment. -/
theorem overlap {N : ℕ} (p e : ℕ → ℝ) (d : ℕ) (K : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hk : ∀ i, e i ≤ K)
    (hz : ∀ i, i ≤ d → e i = 0) :
    ∑ i ∈ range N, p i * e i ≤
      ∑ i ∈ range N, if i ≤ d then 0 else p i * K := by
  apply sum_le_sum
  intro i _
  by_cases h : i ≤ d
  · simp [h, hz i h]
  · rw [if_neg h]
    exact mul_le_mul_of_nonneg_left (hk i) (hp i)

/-- Two positive density roots over a reference mass. -/
theorem change (x y b : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : b ≤ y^2) :
    b*(x-y)^2 ≤ (x^2-y^2)^2 := by
  calc
    _ ≤ (x+y)^2*(x-y)^2 := by
      apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
      nlinarith only [h, sq_nonneg x, mul_nonneg hx hy]
    _ = _ := by ring

/-- Affinities multiply on independent repeated records. -/
theorem repeatCost (a : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1) (m : ℕ) :
    1-a^m ≤ (m:ℝ)*(1-a) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [pow_succ, Nat.cast_succ]
    have h := mul_le_mul_of_nonneg_right hb (show 0 ≤ (m:ℝ)*(1-a) from
      mul_nonneg (Nat.cast_nonneg _) (sub_nonneg.mpr hb))
    nlinarith only [h, mul_le_mul_of_nonneg_left ih ha]

#print axioms overlap
#print axioms change
#print axioms repeatCost
end AnonymousCheck
