import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace DescriptionCheck

/-- Weighted bound on a first-order factor of the centered recurrence. -/
theorem firstOrder (x : ℕ → ℝ) (A B : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (h₀ : x 0 ≤ A) (hs : ∀ i, x (i+1) ≤ 2/3*x i + 4/3*B) :
    ∀ n, x n ≤ 3*A + 4*B := by
  intro n
  induction n with
  | zero => linarith
  | succ n ih => linarith [hs n]

/-- Product of transition probability and next ray mean. -/
theorem ray (s t a b : ℝ) (hs : 0 < s) (ht : 0 < t) (h : b = a/t) :
    (t/s)*b = a/s := by
  rw [h]
  field_simp
  ring

/-- Support over all perturbations forces a dual nonnegative functional
to stay positive after multiplying by the grid weight. -/
theorem corner (z u h c d : ℝ)
    (hz : z ≥ c*h) (hu : |u| ≤ d) (hd : d ≤ c*h) : 0 ≤ z+u := by
  linarith [(abs_le.mp hu).1]

end DescriptionCheck

#print axioms DescriptionCheck.firstOrder
#print axioms DescriptionCheck.ray
#print axioms DescriptionCheck.corner
