import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedBlocks
open Finset

/-- On an opposite pair carrying both flags the second slack is
t(t-1), including the two zero cases. -/
theorem alternative (t : ℤ) :
    0 ≤ (1-t)^2 - 1 + t ∧
    ((1-t)^2 - 1 + t = 0 ↔ t = 0 ∨ t = 1) := by
  rw [show (1-t)^2 - 1 + t = t*(t-1) by ring]
  constructor
  · by_cases h : t ≤ 0
    · exact mul_nonneg_of_nonpos_of_nonpos h (by omega)
    · exact mul_nonneg (by omega) (by omega)
  · rw [mul_eq_zero]
    omega

/-- Twice the number of nonempty labels or fixed positions. -/
theorem twice (a : ℕ) : 2 * a ≤ 2 ^ a := by
  induction a with
  | zero => decide
  | succ a ih =>
    rw [pow_succ]
    cases a with
    | zero => decide
    | succ a => omega

/-- The row mask loses i earlier bits and t further bits. Each of
the t column labels has at least r+s fixed positions. -/
theorem pairMass (rows cols W Z i r s t : ℕ)
    (hr : rows * 2 ^ i * 2 ^ t ≤ W)
    (hc : cols * 2 ^ (r + s) ≤ t * Z) :
    2 * (rows * cols) * 2 ^ i * 2 ^ (r+s) ≤ W * Z := by
  calc
    _ = (rows * 2 ^ i) * (2 * (cols * 2 ^ (r+s))) := by ring
    _ ≤ (rows * 2 ^ i) * (2 * (t * Z)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left 2 hc)
    _ = rows * 2 ^ i * (2*t) * Z := by ring
    _ ≤ rows * 2 ^ i * 2 ^ t * Z :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (twice t))
    _ ≤ _ := Nat.mul_le_mul_right _ hr

/-- Sum over at most r*s pairs and 2^h disjoint pairs per edge.
The items may have different row and column counts. -/
theorem bucket {ι : Type*} (items : Finset ι) (mass : ι → ℕ)
    (W Z i r s h : ℕ)
    (hsize : items.card ≤ r*s*2^h)
    (heach : ∀ x ∈ items, 2 * mass x * 2 ^ i * 2 ^ (r+s) ≤ W*Z) :
    8 * (∑ x ∈ items, mass x) * 2^i ≤ 2^h * W * Z := by
  have b := sum_le_sum heach
  rw [← sum_mul, ← sum_mul, ← mul_sum, sum_const, nsmul_eq_mul] at b
  refine Nat.le_of_mul_le_mul_right ?_ (show 0 < 2^(r+s) by exact Nat.pow_pos (by decide))
  calc
    _ = 4 * (2 * (∑ x ∈ items, mass x) * 2 ^ i * 2 ^ (r+s)) := by ring
    _ ≤ 4 * (items.card * (W * Z)) := Nat.mul_le_mul_left 4 b
    _ ≤ 4 * ((r*s*2^h) * (W * Z)) :=
      Nat.mul_le_mul_left 4 (Nat.mul_le_mul_right _ hsize)
    _ = 2^h * W * Z * ((2*r)*(2*s)) := by ring
    _ ≤ _ := by
      rw [pow_add]
      exact Nat.mul_le_mul_left _ (Nat.mul_le_mul (twice r) (twice s))

/-- Geometric summation over the ordered first forced label.
The order and cardinality hypotheses belong to the combinatorial proof. -/
theorem geometric (B p : ℕ) (f : ℕ → ℕ)
    (cap : ∀ i < p, 8 * f i * 2^i ≤ B) :
    4 * (∑ i ∈ range p, f i) ≤ B := by
  induction p generalizing f with
  | zero => simp
  | succ p ih =>
    have h := ih (fun i => 2 * f (i+1)) (by
      intro i hi
      have := cap (i+1) (by omega)
      rw [pow_succ] at this
      dsimp
      linarith)
    rw [← mul_sum] at h
    have hf := cap 0 (by omega)
    rw [pow_zero, mul_one] at hf
    rw [sum_range_succ']
    omega

#print axioms alternative
#print axioms pairMass
#print axioms bucket
#print axioms geometric
end MixedBlocks
