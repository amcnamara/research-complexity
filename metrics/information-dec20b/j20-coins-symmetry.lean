import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenTables
open Finset

/-- A subprobability on a transcript fiber can be replaced by its
margin-conditioned law, paying the joint TV of the table, even after edits. -/
theorem edited {ι : Type*} (s : Finset ι) (p q test : ι → ℝ)
    (bound : ∀ i ∈ s, |test i| ≤ 1) :
    |∑ i ∈ s, ((p i - q i) * test i)| ≤ ∑ i ∈ s, |p i - q i| := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i hi
  rw [abs_mul]
  exact mul_le_of_le_one_right (abs_nonneg _) (bound i hi)

/-- The uniform errors in (4) need summation only in a central ball. -/
theorem central {ι : Type*} (s : Finset ι) (p q g : ι → ℝ)
    (δ ε scale : ℝ) (hs : 0 ≤ scale)
    (hp : ∀ i ∈ s, |scale * p i - g i| ≤ δ)
    (hq : ∀ i ∈ s, |scale * q i - g i| ≤ ε) :
    scale * (∑ i ∈ s, |p i - q i|) ≤ (s.card : ℝ) * (δ + ε) := by
  rw [mul_sum, ← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum ?_
  intro i hi
  have hp' := abs_le.mp (hp i hi)
  have hq' := abs_le.mp (hq i hi)
  rw [← abs_of_nonneg hs, ← abs_mul, mul_sub]
  exact abs_le.mpr (by constructor <;> linarith)

/-- At fixed unit second norms this is the slack used in (8). -/
theorem refresh (u v lam : ℝ) (hl : 0 ≤ lam) :
    lam * u * v + 1 - lam ≤ 1 - lam / 2 * ((1-u^2) + (1-v^2)) := by
  linarith [mul_nonneg hl (sq_nonneg (u-v))]

/-- Each ordered pair cost in the close-pattern bound. -/
theorem pattern (a b : ℝ) : a * b ≤ (a^2 + b^2) / 2 := by
  linarith [sq_nonneg (a-b)]

#print axioms edited
#print axioms central
#print axioms refresh
#print axioms pattern
end HiddenTables
