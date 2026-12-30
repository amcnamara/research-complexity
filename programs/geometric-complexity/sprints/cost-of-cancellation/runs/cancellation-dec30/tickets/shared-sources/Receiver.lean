import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace SharedSources
open Finset

/-- A change in the bits at tied gates cannot change the first nonzero
total coefficient from an impulse to any of them. The column identity is
evaluated at an arbitrary tied i up to and including that first hit. -/
theorem firstReceiver (n i : ℕ) (T : ℕ → Prop) (a b col newCol : ℕ → ℝ)
    (transfer : ℕ → ℕ → ℝ)
    (same : ∀ k, ¬ T k → b k = a k)
    (past : ∀ k, i ≤ k → transfer i k = 0)
    (first : ∀ k, k < i → T k → col k = 0)
    (change : newCol i = col i +
        ∑ k ∈ range n, transfer i k * (b k - a k) * col k) :
    newCol i = col i := by
  rw [change, add_eq_left]
  apply sum_eq_zero
  intro k _
  rcases lt_or_ge k i with h | h
  · by_cases t : T k
    · rw [first k h t, mul_zero]
    · rw [same k t, sub_self, mul_zero, zero_mul]
  · rw [past k h, zero_mul, zero_mul]

/-- For arbitrary formal words it suffices to preserve the bits whose
total incoming coefficient in this row is nonzero. -/
theorem preserveRow (n : ℕ) (a b transfer later : ℕ → ℝ) (old new : ℝ)
    (same : ∀ k, transfer k ≠ 0 → b k = a k)
    (change : new = old + ∑ k ∈ range n, transfer k * (b k - a k) * later k) :
    new = old := by
  rw [change, add_eq_left]
  apply sum_eq_zero
  intro k _
  by_cases h : transfer k = 0
  · rw [h, zero_mul, zero_mul]
  · rw [same k h, sub_self, mul_zero, zero_mul]

#print axioms firstReceiver
#print axioms preserveRow
end SharedSources
