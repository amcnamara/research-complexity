import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

/-! Identities for the cyclic-window construction on a fixed board. -/
namespace Layers
open Finset

theorem excess (e p marks hits smallMarks smallHits : ℝ)
    (h : e = 1 - hits) (hp : p = 1 - smallHits) (cover : smallMarks = marks) :
    e - p = (marks - hits) - (smallMarks - smallHits) := by
  linarith

theorem inside (e p w : ℝ) (he : e * p = e) :
    e * (p * w) - p * w = (e - p) * w := by
  rw [← mul_assoc, he, sub_mul]

theorem outside (e p u v : ℝ) :
    e * u - p * v = (e - p) * u + p * (u - v) := by
  ring

/-- The reciprocal weights cancel adjacent layers including both boundaries.
    The relation on err is the incidence count after local comparisons. -/
theorem cancel (n : ℕ) (d z : ℝ) (a g err : ℕ → ℝ)
    (start : d * a 0 = 1) (unit : g 0 = 1) (last : g (n+1) = 0)
    (step : ∀ i < n, (d + (i+1:ℕ)) * a (i+1) + (i+1:ℕ) * a i = 0)
    (count : ∀ i ≤ n, z * g i = i * g i + (i+1:ℕ) * g (i+1) + err i) :
    (d + z) * (∑ i ∈ range (n+1), a i * g i) -
      (∑ i ∈ range (n+1), a i * err i) = 1 := by
  have partialSum : ∀ k ≤ n,
      (d + z) * (∑ i ∈ range (k+1), a i * g i) -
        (∑ i ∈ range (k+1), a i * err i) =
        1 + (k+1:ℕ) * a k * g (k+1) := by
    intro k hk
    induction k with
    | zero =>
      simp only [Nat.zero_add, range_one, sum_singleton, unit]
      have h := count 0 (Nat.zero_le _)
      rw [unit] at h
      push_cast at h ⊢
      linear_combination start + a 0 * h
    | succ k ih =>
      rw [sum_range_succ, sum_range_succ _ (k+1)]
      have h := count (k+1) hk
      have t := step k hk
      have old := ih (Nat.le_of_succ_le hk)
      push_cast at h t old ⊢
      linear_combination old + a (k+1) * h + g (k+1) * t
  simpa only [last, mul_zero, add_zero] using partialSum n le_rfl

#print axioms excess
#print axioms inside
#print axioms outside
#print axioms cancel
end Layers
