import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PanelRate
open Finset

/-- A lower density for every tuple implies a variance bound on contrasts.
The underlying zero sum is unweighted, the centering constant arbitrary. -/
theorem contrast {ι : Type} [Fintype ι] (q v : ι → ℝ) (b c : ℝ)
    (hb : 0 ≤ b) (floor : ∀ i, b ≤ q i) (hz : ∑ i, v i = 0) :
    b * ∑ i, (v i)^2 ≤ ∑ i, q i * (v i - c)^2 := by
  have extra : (0 : ℝ) ≤ ∑ _i : ι, c^2 := sum_nonneg fun _ _ ↦ sq_nonneg c
  have expand : (∑ i, (v i - c)^2) =
      (∑ i, (v i)^2) - (2*c)*(∑ i, v i) + ∑ _i : ι, c^2 := by
    rw [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by ring
  rw [hz, mul_zero, sub_zero] at expand
  calc
    _ ≤ b * ∑ i, (v i - c)^2 :=
      mul_le_mul_of_nonneg_left (by rw [expand]; exact le_add_of_nonneg_right extra) hb
    _ = ∑ i, b * (v i - c)^2 := mul_sum _ _ _
    _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (floor i) (sq_nonneg _)

/-- Appending one unspecified draw does not change a prefix monomial. -/
theorem pad {ι : Type} [Fintype ι] (p : ι → ℝ) (a : ℝ)
    (hp : ∑ i, p i = 1) : (∑ i, a * p i) = a := by
  rw [← mul_sum, hp, mul_one]

#print axioms contrast
#print axioms pad
end PanelRate
