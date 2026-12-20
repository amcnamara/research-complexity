import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace ReadoutLength

/-- On a record of given total, the background constraint can be
applied to the marked word. This form uses addition mod four. -/
theorem moveRestriction {G : Type*} [AddCommGroup G] [DecidableEq G] (t a b h : G)
    (ht : t = a + b) (x : ℝ) :
    (if b = h then x else 0) = (if a = t-h then x else 0) := by
  have e : a = t-h ↔ b = h := by
    rw [eq_sub_iff_add_eq, ht, add_right_inj, eq_comm]
  simp only [e]

/-- Move a cell-dependent restricted density through the linear
response. The inner expectation becomes a Fourier coefficient of one
fixed encoding, common to all placements of the marked sites. -/
theorem lift {Y A : Type*} (words : Finset Y) (masks : Finset A)
    (d cell : Y → ℝ) (sign : A → Y → ℝ) (coeff : A → ℝ)
    (h : ∀ y ∈ words, d y = ∑ a ∈ masks, coeff a * sign a y) :
    ∑ y ∈ words, cell y * d y =
    ∑ a ∈ masks, coeff a * ∑ y ∈ words, cell y * sign a y := by
  calc
    _ = ∑ y ∈ words, ∑ a ∈ masks, coeff a * (cell y * sign a y) := by
      refine sum_congr rfl fun y hy => ?_
      rw [h y hy, mul_sum]
      exact sum_congr rfl fun a _ => by ring
    _ = _ := by rw [sum_comm]; simp only [mul_sum]

/-- Every cell can use a different bounded coefficient. Sum absolute
responses first, before any squared level estimate. -/
theorem cells {O A : Type*} (outputs : Finset O) (masks : Finset A)
    (coeff z : O → A → ℝ)
    (hc : ∀ o ∈ outputs, ∀ a ∈ masks, |coeff o a| ≤ 2) :
    ∑ o ∈ outputs, |∑ a ∈ masks, coeff o a * z o a| ≤
      2 * ∑ a ∈ masks, ∑ o ∈ outputs, |z o a| := by
  rw [sum_comm (s := masks) (t := outputs), mul_sum]
  apply sum_le_sum
  intro o ho
  rw [mul_sum]
  apply (abs_sum_le_sum_abs _ _).trans
  apply sum_le_sum
  intro a ha
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right (hc o ho a ha) (abs_nonneg _)

/-- For the ratio of consecutive weighted level dimensions, with
delta = r / W, j+1 ≤ 6r and 12W ≤ n. -/
theorem levelStep (n W r j : ℝ) (hw : 0 ≤ W) (hr : 0 ≤ r)
    (hs : j+1 ≤ 6*r) (hrw : r ≤ W) (hn : 12*W ≤ n) :
    W * (j+1) ≤ r * (n-j) := by
  have ht : 6*W ≤ n-j := by linarith
  nlinarith only [mul_le_mul_of_nonneg_left hs hw, mul_le_mul_of_nonneg_left ht hr]

/-- A uniform second moment for the cell Fourier mass of each mask
controls the same moment for the entire observed variation. No
independence of different masks is required. -/
theorem layoutBound {P A : Type*} (layouts : Finset P) (masks : Finset A)
    (gap : P → ℝ) (z : P → A → ℝ) (C : ℝ)
    (hgap : ∀ i ∈ layouts, 0 ≤ gap i ∧ gap i ≤ 4 * ∑ a ∈ masks, z i a)
    (hlev : ∀ a ∈ masks, ∑ i ∈ layouts, (z i a)^2 ≤ C) :
    ∑ i ∈ layouts, (gap i)^2 ≤ 16 * (masks.card : ℝ)^2 * C := by
  calc
    _ ≤ ∑ i ∈ layouts, (16 * (masks.card : ℝ)) * ∑ a ∈ masks, (z i a)^2 := by
      apply sum_le_sum
      intro i hi
      have h := pow_le_pow_left₀ (hgap i hi).1 (hgap i hi).2 2
      have k : (∑ a ∈ masks, z i a)^2 ≤ (masks.card : ℝ) * ∑ a ∈ masks, (z i a)^2 :=
        sq_sum_le_card_mul_sum_sq
      linarith only [h, k]
    _ ≤ _ := by
      rw [← mul_sum, sum_comm]
      have h : ∑ a ∈ masks, ∑ i ∈ layouts, (z i a)^2 ≤ (masks.card : ℝ) * C := by
        simpa only [sum_const, nsmul_eq_mul] using sum_le_sum hlev
      have ht : 0 ≤ 16 * (masks.card : ℝ) := by positivity
      linarith only [mul_le_mul_of_nonneg_left h ht]

#print axioms layoutBound
#print axioms moveRestriction
#print axioms lift
#print axioms cells
#print axioms levelStep
end ReadoutLength
