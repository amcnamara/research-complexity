import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DyadicLabels
open Finset

/-- Columns are record prefixes, rows are side observations.
The right side keeps the terminal observation explicit. -/
theorem telescope (a : ℕ → ℕ → ℝ) (n : ℕ) :
    ∑ j ∈ range n, (a j (j+1) - a j j) =
      (∑ j ∈ range n, (a j (j+1) - a (j+1) (j+1))) + a n n - a 0 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ, ih]
    ring

/-- Revealing a fraction w at overlap parameter b, relative to the
next observation, with entropy derivative at least j. -/
theorem increment (b w t j h g : ℝ) (hw : 0 ≤ w) (he : w*b = t)
    (hc : j*b/3 ≤ h-g) : t*j/3 ≤ w*(h-g) := by
  rw [← he]
  calc
    _ = w*(j*b/3) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hc hw

theorem price (t : ℝ) (p : ℕ → ℝ)
    (h : ∀ j : ℕ, t*((j : ℝ)+1)/3 ≤ p j) (n : ℕ) :
    t*n*((n : ℝ)+1)/6 ≤ ∑ j ∈ range n, p j := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.cast_succ]
    linarith [h n]

/-- Revealing the retention indicator separately costs one bit per band. -/
theorem selection (i sel bad err β p : ℝ) (hb : 0 ≤ β)
    (hbad : 0 ≤ bad) (he : p-err ≤ sel)
    (h : β*sel+bad ≤ i+1) : β*p - β*err - 1 ≤ i := by
  linarith [mul_le_mul_of_nonneg_left he hb]

#print axioms telescope
#print axioms increment
#print axioms price
#print axioms selection
end DyadicLabels
