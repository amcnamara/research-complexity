import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ToleranceReadout

/-- Successive hybrids change one draw at a time. -/
theorem hybrid (p : ℕ → ℚ) (v : ℚ) (h : ∀ i, |p (i+1) - p i| ≤ v) (r : ℕ) :
    |p r - p 0| ≤ (r : ℚ) * v := by
  induction r with
  | zero => simp
  | succ r ih =>
    have t := abs_sub_le (p (r+1)) (p r) (p 0)
    push_cast
    linarith [h r]

def loss (x y : Bool) : ℕ := if x = y then 0 else 1

theorem repeat_triangle {n : ℕ} (x y : Fin n → Bool)
    (reply : Fin n → Fin 8 → Bool) :
    8 * (∑ i, loss (x i) (y i)) ≤
    (∑ i, ∑ j, loss (x i) (reply i j)) + (∑ i, ∑ j, loss (y i) (reply i j)) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  rw [← Finset.sum_add_distrib]
  have h : (∑ _ : Fin 8, loss (x i) (y i)) = 8 * loss (x i) (y i) := by simp
  rw [← h]
  apply Finset.sum_le_sum
  intro j _
  cases x i <;> cases y i <;> cases reply i j <;> decide

/-- Apply at the separating map, with dirty rows charged eight times each. -/
theorem readout (n errors dirty left right apart : ℕ)
    (slack : 2*(errors+8*dirty) < 8*apart)
    (actual : left ≤ errors+8*dirty) (chosen : right ≤ errors+8*dirty)
    (triangle : 8*n ≤ left+right) : n < apart := by omega

/-- Total loss from clean and exceptional columns, then grid rounding.
    g is the fraction of bad columns and u the target 1/q. -/
theorem fractions (good bad g u rounding : ℚ)
    (h : 0 ≤ g) (h' : g ≤ u) (hg : good ≤ u) (hb : bad ≤ 1)
    (h1 : g ≤ 1) (hr : rounding ≤ u) :
    (1-g)*good + g*bad + rounding ≤ 3*u := by
  linarith [mul_le_mul_of_nonneg_left hg (sub_nonneg.mpr h1),
    mul_le_mul_of_nonneg_left hb h, mul_nonneg h (h.trans h')]

#print axioms hybrid
#print axioms repeat_triangle
#print axioms readout
#print axioms fractions
end ToleranceReadout
