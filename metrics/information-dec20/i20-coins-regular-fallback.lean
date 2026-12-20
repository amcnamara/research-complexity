import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Fallback

/-- The result of splitting E[G_next 1_{H≤v²}] at G=v on
a coupling sharing the less informative observation. -/
theorem small {v a b : ℝ} (pos : 0 < v) (left : a ≤ v)
    (right : v*b ≤ v^2) : a + b ≤ 2*v := by
  have h : b ≤ v := by
    apply le_of_mul_le_mul_left _ pos
    nlinarith
  linarith

/-- Level counts for one letter. 'a' are activity flags,
'b' are the observable surrogate flags. -/
theorem changes (a b : ℕ → ℝ) (h : ∀ j, a (j+1) ≤ b j)
    (n : ℕ) : (∑ j ∈ Finset.range n, (a j - b j)) ≤ a 0 - a n := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ]
    linarith [h k]

#print axioms small
#print axioms changes
end Fallback
