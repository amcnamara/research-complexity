import Mathlib.Tactic

namespace LiftThree.Guard.Crossing

/-- One adding step crosses exactly at the previous boundary. -/
theorem step (x i : ℕ) (add : Bool) :
    ((i < x + add.toNat) ∧ ¬ (i < x)) ↔ (i = x ∧ add = true) := by
  cases add <;> simp
  omega

/-- A count selector can take the entire initial atom. It loses
    the sum of crossing flows on all d subsequent steps. -/
theorem toll (tail atom jump : ℕ → ℝ) (d : ℕ)
    (flow : ∀ j, tail (j+1) = tail j + atom j * jump j) :
    tail 0 + atom 0 - tail d =
      atom 0 - ∑ j ∈ Finset.range d, atom j * jump j := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [Finset.sum_range_succ, flow]
    linarith

/-- Twice the sum of all indices, valid at all window lengths. -/
theorem indices (d : ℕ) :
    2 * (∑ j ∈ Finset.range d, (j : ℝ)) = (d : ℝ) * (d - 1 : ℝ) := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [Finset.sum_range_succ, mul_add, ih, Nat.cast_succ]
    ring

/-- The full linear displacement cancels at the critical retention,
    including an odd number of retained bits. -/
theorem firstOrder (d : ℕ) (n r : ℝ) (hr : r ≠ 0) (hu : n-r ≠ 0) :
    (∑ j ∈ Finset.range d, (-2/r + 4 * (j : ℝ) / (n-r))) =
      d * (2 * ((d : ℝ) * r - n) / (r * (n-r))) := by
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      ← Finset.sum_div, ← Finset.mul_sum]
  have h := indices d
  field_simp
  linear_combination 2 * r * h

/-- Passage from the averaged normalized toll to the residual gap. -/
theorem residual (p ρ n x r e : ℝ) :
    p - p * ρ * (1 + 2 * x * (ρ*n - n) / (r * (n-r)) + e) =
    p * ((1-ρ) * (1 + 2*ρ*n*x / (r * (n-r))) - ρ*e) := by
  simp only [div_eq_mul_inv]
  ring

#print axioms step
#print axioms toll
#print axioms indices
#print axioms firstOrder
#print axioms residual

end LiftThree.Guard.Crossing
