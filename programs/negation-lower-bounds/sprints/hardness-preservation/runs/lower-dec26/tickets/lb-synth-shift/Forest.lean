import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ForestShift
open Finset

/-- Multiplicities of the one-, two- and three-vertex trees span
all integer adjustments to (vertices, components, independence). -/
theorem repair (n k a : ℤ) :
    ∃ u v w : ℤ, u + 2*v + 3*w = n ∧ u + v + w = k ∧ u + v + 2*w = a := by
  refine ⟨k - n + a, n + k - 2*a, a - k, ?_, ?_, ?_⟩ <;> ring

/-- Uncorrelated residuals are used for the Gaussian cost in three
coordinates. This is the finite weighted projection inequality. -/
theorem project {T : Type} (s : Finset T) (μ r h : T → ℝ)
    (nn : ∀ i ∈ s, 0 ≤ μ i) (ortho : ∑ i ∈ s, μ i * r i = 0)
    (orthoH : ∑ i ∈ s, μ i * r i * h i = 0) (a b : ℝ) :
    ∑ i ∈ s, μ i * (r i)^2 ≤ ∑ i ∈ s, μ i * (r i + a*h i + b)^2 := by
  have cross : ∑ i ∈ s, μ i * r i * (a*h i + b) = 0 := by
    have e (i : T) : μ i * r i * (a*h i + b) =
        (μ i * r i * h i) * a + (μ i * r i) * b := by ring
    simp_rw [e]
    rw [sum_add_distrib, ← sum_mul, ← sum_mul, orthoH, ortho, zero_mul, zero_mul, zero_add]
  calc
    _ = ∑ i ∈ s, (μ i * (r i)^2 + 2 * (μ i * r i * (a*h i + b))) := by
      rw [sum_add_distrib, ← mul_sum, cross, mul_zero, add_zero]
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      linarith only [mul_nonneg (nn i hi) (sq_nonneg (a*h i+b))]

/-- The mark α minus half the sum of size and component count. -/
theorem markBound (j a : ℝ) (size : 4 ≤ j) (lo : j/2 ≤ a) (hi : a ≤ j-1) :
    (a-(j+1)/2)^2 ≤ ((j-3)/2)^2 := by
  have x : 0 ≤ (j-3)/2 - (a-(j+1)/2) := by linarith
  have y : 0 ≤ (j-3)/2 + (a-(j+1)/2) := by linarith
  linarith only [mul_nonneg x y]

theorem geometric (f : ℕ → ℝ) (nn : ∀ i, 0 ≤ f i)
    (ratio : ∀ i, f (i+1) ≤ (3/5) * f i) (n : ℕ) :
    (∑ i ∈ range n, f i) ≤ (5/2)*f 0 := by
  have h (k : ℕ) : (∑ i ∈ range k, f i) + (5/2)*f k ≤ (5/2)*f 0 := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [sum_range_succ]
      linarith [ratio k]
  linarith [h n, nn n]

/-- Units are the intensity of two-vertex trees. The terms of size
four and five use the mark bound exactly, then the majorant replaces
(j-3)^2 by j^2. All inputs are upper bounds at z ≤ 11/50. -/
theorem half (v4 v5 : ℝ) (f : ℕ → ℝ) (n : ℕ)
    (four : v4 ≤ (4:ℝ)^2 * (11/50)^2 / (2*24))
    (five : v5 ≤ (5:ℝ)^3 * (11/50)^3 * 4 / (2*120))
    (six : f 0 ≤ (6:ℝ)^6 * (11/50)^4 / (2*720))
    (nn : ∀ i, 0 ≤ f i) (ratio : ∀ i, f (i+1) ≤ (3/5) * f i) :
    1/4 + v4 + v5 + (∑ i ∈ range n, f i) ≤ (12:ℝ)/25 := by
  linarith [geometric f nn ratio n]

#print axioms repair
#print axioms project
#print axioms markBound
#print axioms geometric
#print axioms half
end ForestShift
