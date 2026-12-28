import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace MovingPrefix
open Finset

-- Rounding has already occurred. Clipping must protect even an
-- exceptional length at which the original estimate exceeds capacity.
theorem clip (a guess cap : ℤ) (lo : 0 ≤ a) (hi : a ≤ cap) :
    |min cap (max 0 guess) - a| ≤ |guess-a| := by
  rw [abs_le]
  have h := le_abs_self (guess-a)
  have k := neg_le_abs (guess-a)
  omega

-- e are signed cell errors, with one partial cell left over.
theorem cut (all earlier : Finset ℕ) (sub : earlier ⊆ all) (e : ℕ → ℝ)
    (x y cap : ℝ) (lx : 0 ≤ x) (ux : x ≤ cap) (ly : 0 ≤ y) (uy : y ≤ cap) :
    |(∑ i ∈ earlier, e i) + (x-y)| ≤ (∑ i ∈ all, |e i|) + cap := by
  have h : |x-y| ≤ cap := abs_le.mpr ⟨by linarith, by linarith⟩
  exact (abs_add_le _ _).trans (add_le_add
    ((abs_sum_le_sum_abs _ _).trans
      (sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => abs_nonneg _))) h)

-- Use a common weight for a fixed source and exponent. The bad
-- positions need not match between different cells.
theorem aggregate (cells lengths : Finset ℕ) (cost : ℕ → ℕ → ℝ)
    (partialCost : ℕ → ℝ) (C B : ℝ)
    (cell : ∀ j ∈ cells, ∑ r ∈ lengths, cost r j ≤ C)
    (cuts : ∀ r ∈ lengths, partialCost r ≤ (∑ j ∈ cells, cost r j) + B) :
    ∑ r ∈ lengths, partialCost r ≤ cells.card * C + lengths.card * B := by
  have h := sum_le_sum cuts
  rw [sum_add_distrib, sum_comm, sum_const, nsmul_eq_mul] at h
  have g := sum_le_sum cell
  rw [sum_const, nsmul_eq_mul] at g
  exact h.trans (add_le_add_right g _)

-- No cancellation between the two endpoint errors is assumed.
theorem window (left right : ℝ) (u v : ℕ → ℝ)
    (offsets : Finset ℕ) :
    |∑ i ∈ offsets, ((v i - u i) - (right - left))| ≤
    ∑ i ∈ offsets, (|v i - right| + |u i - left|) := by
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum ?_)
  intro i _
  rw [show v i - u i - (right-left) = (v i - right) - (u i - left) by
    abel]
  exact abs_sub _ _

-- L1 mass of band errors, charged at every later horizon.
theorem spread (bands horizons : Finset ℕ) (K : ℕ → ℕ → ℝ)
    (mass : ℕ → ℝ) (C : ℝ)
    (pos : ∀ i ∈ bands, 0 ≤ mass i)
    (column : ∀ i ∈ bands, ∑ h ∈ horizons, K i h ≤ C) :
    (∑ h ∈ horizons, ∑ i ∈ bands, mass i * K i h) ≤
    (∑ i ∈ bands, mass i) * C := by
  rw [sum_comm, sum_mul]
  refine sum_le_sum (fun i hi => ?_)
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left (column i hi) (pos i hi)

#print axioms clip
#print axioms cut
#print axioms aggregate
#print axioms window
#print axioms spread
end MovingPrefix
