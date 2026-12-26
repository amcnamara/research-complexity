import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace Hidden

/-- Monotone coupling of two slices. Consume any joint law with the
    indicated marginals, indexed by the complete order of positions. -/
theorem slice {I : Type} (s : Finset I) (P a b : I → ℝ)
    (pos : ∀ i ∈ s, 0 ≤ P i) (ord : ∀ i ∈ s, a i ≤ b i) :
    ∑ i ∈ s, P i * a i ≤ ∑ i ∈ s, P i * b i :=
  sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (ord i hi) (pos i hi)

/-- The response outside the selected layer is ordered in both
    hypothetical labels when the band fits within the separation. -/
theorem band (l d w z : ℕ) (gap : w+d ≤ z) :
    (l ≤ w → l+d ≤ z) := by omega

/-- A response depending on just one data edge has the same average
    under any distribution with the correct one-edge marginal. -/
theorem single {I : Type} (s : Finset I) (P x : I → ℝ)
    (total : ∑ i ∈ s, P i = 1) (a b p : ℝ)
    (marg : ∑ i ∈ s, P i * x i = p) :
    ∑ i ∈ s, P i * (a + x i * (b-a)) = a + p*(b-a) := by
  simp_rw [mul_add, ← mul_assoc]
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, marg, total, one_mul]

/-- Combine the two separate marginal comparisons. There need not be
    one common relevant position for the provisional answers. -/
theorem pair (y n v u err : ℝ) (yes : y ≤ v + err) (no : u ≤ n + err) :
    y - n ≤ v - u + 2 * err := by linarith

theorem embed (k a b : ℕ) (positive : 0 < k)
    (cross : 5*a ≤ 4*k) (outside : 32*b ≤ 4*k) : a+b < k := by omega

/-- A bounded adverse contribution may occur on bad embeddings. -/
theorem transfer (g gap hit bad fail : ℝ) (small : g ≤ 1) (pos : 0 ≤ bad)
    (law : g*(1-bad)-bad ≤ gap) (hide : gap ≤ hit + 2*fail) :
    g ≤ hit + 2*fail + 2*bad := by
  linarith [mul_le_mul_of_nonneg_right small pos]

#print axioms slice
#print axioms band
#print axioms single
#print axioms pair
#print axioms embed
#print axioms transfer

end Hidden
