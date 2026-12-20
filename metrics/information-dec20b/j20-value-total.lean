import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountTotal

/-- Absolute row-sum estimate on an entry of the signed quadratic form. -/
theorem entry (a b g : ℝ) :
    2*a*b*g ≤ (a^2+b^2)*|g| := by
  calc
    _ ≤ |2*a*b*g| := le_abs_self _
    _ = 2 * |a| * |b| * |g| := by simp [abs_mul]
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
      nlinarith [sq_nonneg (|a|-|b|), sq_abs a, sq_abs b]

/-- Cauchy cancellation after the row-sum estimate is applied
with coefficients equal to the test discrepancies. -/
theorem discrepancy (a b c : ℝ) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : a^2 ≤ a*b*c) : a ≤ b*c := by
  by_contra! g
  have ha := lt_of_le_of_lt (mul_nonneg hb hc) g
  nlinarith [mul_lt_mul_of_pos_left g ha]

/-- Leaf weights pay the square root of the leaf count. -/
theorem leaves {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (h : ∑ i ∈ s, (w i)^2 = 1) :
    (∑ i ∈ s, w i)^2 ≤ (s.card : ℝ) := by
  have t := Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) w
  simpa [h] using t

#print axioms entry
#print axioms discrepancy
#print axioms leaves
end CountTotal
