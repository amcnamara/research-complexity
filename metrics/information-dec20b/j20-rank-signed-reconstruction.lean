import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace SignedReconstruction

open Finset

/-- The last level is controlled by every earlier one. -/
theorem averaged (a : ℕ → ℝ) (n : ℕ) (C : ℝ) (hn : 0 < (n : ℝ))
    (power : ∀ j, j < n → a n ≤ C*a j) :
    a n ≤ (C/n)*(∑ j ∈ range n, a j) := by
  have h := sum_le_sum (s := range n)
    (fun j hj => power j (mem_range.mp hj))
  rw [sum_const, card_range, nsmul_eq_mul, ← mul_sum] at h
  rw [div_mul_eq_mul_div]
  apply (le_div_iff₀ hn).mpr
  rw [mul_comm]
  exact h

/-- Apply the average after decomposing by initial letter. -/
theorem shift (a : ℕ → ℝ) (n : ℕ) (C : ℝ) (hn : 0 < (n : ℝ))
    (h0 : 0 ≤ a 0) (power : ∀ j, j < n → a n ≤ C*a j) :
    (∑ j ∈ range n, a (j+1)) ≤ (1+C/n)*(∑ j ∈ range n, a j) := by
  have h := sum_range_succ a n
  rw [sum_range_succ'] at h
  linarith only [h0, h, averaged a n C hn power]

/-- Gap certificate using total mass one and absolute mass 1+2S. -/
theorem test (S R G : ℝ) (hr : 1 ≤ R)
    (lo : 1+2*S ≤ G) (hi : G ≤ 2*(1+2*S)) :
    (S ≤ 2*R → G ≤ 2*(1+4*R)) ∧ (G ≤ 2*(1+4*R) → S ≤ 5*R) := by
  constructor <;> intro h <;> linarith

theorem normalize (m err : ℝ) (hm : 1/2 < m) (he : |1-m| ≤ err) :
    (err+|1-m|)/m ≤ 4*err := by
  have hp : 0 < m := by linarith
  have hz := le_trans (abs_nonneg _) he
  apply (div_le_iff₀ hp).mpr
  nlinarith only [he, mul_le_mul_of_nonneg_left hm.le hz]

#print axioms averaged
#print axioms shift
#print axioms test
#print axioms normalize
end SignedReconstruction
