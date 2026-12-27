import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The adjacent-ratio test in the conditional slice argument, and use
of surviving masses in a signed product estimate. -/
namespace LiftComparison.Counts

open Finset

theorem ratio (n a k : ℝ) :
    (n - a - k) * (k+1) - (k-a+1) * (n-k) = a * (n-2*k-1) := by
  ring

theorem rises (n a k : ℝ) (ha : 0 ≤ a) (hk : 2*k+1 ≤ n) :
    (k-a+1) * (n-k) ≤ (n-a-k) * (k+1) := by
  rw [← sub_nonneg, ratio]
  exact mul_nonneg ha (by linarith)

theorem falls (n a k : ℝ) (ha : 0 ≤ a) (hk : n ≤ 2*k+1) :
    (n-a-k) * (k+1) ≤ (k-a+1) * (n-k) := by
  rw [← sub_nonpos, ratio]
  exact mul_nonpos_of_nonneg_of_nonpos ha (by linarith)

theorem keep (x r c : ℝ) (hs : x + r + c = 1) (hr : 64*r^2 ≤ 1)
    (hc : 64*c^2 ≤ 1) : 3/4 ≤ x := by
  have upper (y : ℝ) (h : 64*y^2 ≤ 1) : y ≤ 1/8 := by
    nlinarith [sq_nonneg (8*y-1)]
  linarith [upper r hr, upper c hc]

/-- A cover with cheap vertex markings cannot have small mean and few copies. -/
theorem copies {I : Type} (s : Finset I) (u v : I → ℝ) (a : ℝ)
    (ha : 0 ≤ a) (hw : a ≤ ∑ i ∈ s, u i * v i) :
    a^2 ≤ (∑ i ∈ s, u i ^ 2) * ∑ i ∈ s, v i ^ 2 :=
  (pow_le_pow_left₀ ha hw 2).trans (sum_mul_sq_le_sq_mul_sq s u v)

#print axioms ratio
#print axioms rises
#print axioms falls
#print axioms keep
#print axioms copies
end LiftComparison.Counts
