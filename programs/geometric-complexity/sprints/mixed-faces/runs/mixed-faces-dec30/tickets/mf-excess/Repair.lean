import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace MixedRepair

/-- At fixed label the first-bank affine term is nonnegative on the
cube. Opposite corners tight at zero force any complementary pair to vanish. -/
theorem affineCorners (zero full a b : ℝ) (h : a+b=zero+full)
    (hz : zero = 0) (hf : full = 0) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a = 0 ∧ b = 0 := by
  constructor <;> linarith

/-- Subtract the negative coefficients at their maximizing cell value,
retaining an explicit nonnegative remainder. -/
theorem oneCoefficient (w z y : ℝ) (hz : 0 ≤ z) (hy : z ≤ y) :
    min w 0 * y ≤ w * z := by
  rcases le_total w 0 with hw | hw
  · rw [min_eq_left hw]
    exact mul_le_mul_of_nonpos_left hy hw
  · rw [min_eq_right hw, zero_mul]
    exact mul_nonneg hw hz

/-- One column of the mixed matrix, with label-specific first moments. -/
theorem column {ι κ : Type*} (labels : Finset ι) (bits : Finset κ)
    (y c : ι → ℝ) (z w : κ → ℝ)
    (nonneg : ∀ j ∈ labels, 0 ≤ y j)
    (cell : ∀ a ∈ bits, 0 ≤ z a ∧ z a ≤ ∑ j ∈ labels, y j)
    (tested : ∀ j ∈ labels, 0 ≤ c j + ∑ a ∈ bits, min (w a) 0) :
    0 ≤ (∑ j ∈ labels, c j * y j) + ∑ a ∈ bits, w a * z a := by
  have h1 : 0 ≤ ∑ j ∈ labels, (c j + ∑ a ∈ bits, min (w a) 0) * y j :=
    sum_nonneg fun j hj => mul_nonneg (tested j hj) (nonneg j hj)
  simp only [add_mul, sum_add_distrib, ← mul_sum] at h1
  have h2 := sum_le_sum (fun a ha =>
    oneCoefficient (w a) (z a) _ (cell a ha).1 (cell a ha).2)
  rw [← sum_mul] at h2
  linarith

theorem twoCopies (ordinary repair residual : ℝ)
    (rebuild : ordinary ≤ repair + repair + residual) :
    (ordinary-residual)/2 ≤ repair := by
  linarith

/-- The cost that can be absent from both collections on any near optimum. -/
theorem unused {ι : Type*} [DecidableEq ι] (rows first second : Finset ι)
    (contained : first ∪ second ⊆ rows)
    (ordinary extra delta residual : ℕ)
    (small : rows.card ≤ ordinary + extra)
    (rebuild : ordinary ≤ (first ∪ second).card + residual + delta) :
    (rows \ (first ∪ second)).card ≤ extra + residual + delta := by
  rw [card_sdiff contained]
  omega

#print axioms affineCorners
#print axioms oneCoefficient
#print axioms column
#print axioms twoCopies
#print axioms unused
end MixedRepair
