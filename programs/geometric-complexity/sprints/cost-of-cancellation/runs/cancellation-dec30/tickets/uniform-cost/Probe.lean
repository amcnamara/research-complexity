import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace FiniteInfluence

/-- A lower bound at the center and two upper bounds suffice. -/
theorem trap (T g h p v : ℝ) (base : g - 1 ≤ h)
    (pos : h + T * v ≤ g + T * p + 1)
    (neg : h - T * v ≤ g - T * p + 1) :
    |T * (v - p)| ≤ 2 := by
  rw [abs_le]
  constructor <;> linarith

/-- Control the residual score on an arbitrary row from coordinate errors. -/
theorem row {ι : Type*} [Fintype ι] (T : ℝ) (w v p : ι → ℝ) (B : ℝ)
    (budget : ∑ i, |w i| ≤ B) (err : ∀ i, |T * (v i - p i)| ≤ 2) :
    |∑ i, w i * (T * (v i - p i))| ≤ 2 * B := by
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ i, 2 * |w i| := by
      apply Finset.sum_le_sum
      intro i _
      rw [abs_mul, mul_comm]
      exact mul_le_mul_of_nonneg_right (err i) (abs_nonneg _)
    _ ≤ 2 * B := by rw [← Finset.mul_sum]; linarith

/-- Conditional probability mass lost on failed restrictions.
    h is good mass, f is failure mass and a is good mass on successes. -/
theorem survivor (h f a cap : ℝ) (split : h ≤ a + f)
    (budget : f ≤ cap) (nonneg : 0 ≤ a) :
    max 0 (h - cap) ≤ a := by
  exact max_le nonneg (by linarith)

/-- The diagonal after centering at a fixed bit has unchanged magnitude. -/
theorem diagonal (b v : ℝ) (bit : b = 0 ∨ b = 1) :
    |(2 * b - 1) * v| = |v| := by
  rcases bit with h | h <;> rw [h] <;> norm_num

#print axioms trap
#print axioms row
#print axioms survivor
#print axioms diagonal
end FiniteInfluence
