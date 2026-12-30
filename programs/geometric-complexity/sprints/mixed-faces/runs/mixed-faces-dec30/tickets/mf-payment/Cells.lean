import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedCells
open Finset

theorem twice (a : ℕ) : 2 * a ≤ 2 ^ a := by
  induction a with
  | zero => decide
  | succ a ih =>
    rw [pow_succ]
    cases a with
    | zero => decide
    | succ a => omega

/-- Rectangles involve r left indices and s right indices at t labels.
W and Z count all masks and all two-bank words, respectively. -/
theorem capacity (rows cols W Z r s t : ℕ)
    (hr : rows * 2 ^ t ≤ r * s * W)
    (hc : cols * 2 ^ (r + s) ≤ t * Z) :
    8 * (rows * cols) ≤ W * Z := by
  have h : 8 * (r * s * t) ≤ 2 ^ t * 2 ^ (r + s) := by
    rw [pow_add]
    calc
      _ = 2 * t * (2 * r * (2 * s)) := by ring
      _ ≤ _ := Nat.mul_le_mul (twice t) (Nat.mul_le_mul (twice r) (twice s))
  refine (Nat.le_of_mul_le_mul_right ?_ (show 0 < 2 ^ t * 2 ^ (r + s) by
    exact Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))))
  calc
    _ = 8 * ((rows * 2 ^ t) * (cols * 2 ^ (r + s))) := by ring
    _ ≤ 8 * ((r * s * W) * (t * Z)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul hr hc)
    _ = W * Z * (8 * (r * s * t)) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ h

theorem count {ι : Type*} (indices : Finset ι) (rows cols : ι → ℕ)
    (p m W Z : ℕ) (hW : 0 < W) (hZ : 0 < Z)
    (cover : 4 * p * m ^ 2 * (W * Z) ≤ 8 * ∑ i ∈ indices, rows i * cols i)
    (bound : ∀ i ∈ indices, 8 * (rows i * cols i) ≤ W * Z) :
    4 * p * m ^ 2 ≤ indices.card := by
  rw [mul_sum] at cover
  have h := cover.trans (sum_le_sum bound)
  rw [sum_const, nsmul_eq_mul] at h
  exact Nat.le_of_mul_le_mul_right h (Nat.mul_pos hW hZ)

#print axioms capacity
#print axioms count
end MixedCells
