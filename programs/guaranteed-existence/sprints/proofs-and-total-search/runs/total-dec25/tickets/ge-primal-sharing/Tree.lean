import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace PivotTree
open Finset

variable {P W : Type*}

/-- A proof has value one after each sequence of cuts. Count a sequence
    against a term only if the actual terminal evaluation is nonzero. -/
theorem charge (paths : Finset P) (terms : Finset W)
    (c : W → ℝ) (score : P → W → ℝ) (B : ℝ)
    (valid : ∀ p ∈ paths, ∑ w ∈ terms, c w * score p w = 1)
    (bound : ∀ p ∈ paths, ∀ w ∈ terms, |score p w| ≤ B) :
    (#paths : ℝ) ≤ ∑ w ∈ terms,
      |c w| * ((#(paths.filter fun p => score p w ≠ 0) : ℝ) * B) := by
  calc
    _ = ∑ _p ∈ paths, (1 : ℝ) := by simp
    _ ≤ ∑ p ∈ paths, ∑ w ∈ terms, |c w| * |score p w| := by
      refine sum_le_sum fun p hp => ?_
      simpa only [valid p hp, abs_one, abs_mul] using
        abs_sum_le_sum_abs (fun w => c w * score p w) terms
    _ ≤ _ := by
      rw [sum_comm]
      refine sum_le_sum fun w hw => ?_
      rw [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      let live := paths.filter fun p => score p w ≠ 0
      calc
        _ = ∑ p ∈ live, |score p w| := by
          apply (sum_subset (filter_subset _ _) ?_).symm
          intro p hp no
          have e : score p w = 0 := by
            by_contra h
            exact no (mem_filter.mpr ⟨hp, h⟩)
          rw [e, abs_zero]
        _ ≤ ∑ _p ∈ live, B :=
          sum_le_sum fun p hp => bound p (mem_filter.mp hp).1 w hw
        _ = _ := by simp [live]

/-- At sizes M times a power of two, the two directions of each split give
    a whole current size in multiplicity, including the last split. -/
theorem dyadic (N : ℕ → ℕ) (M : ℕ) (base : N M = 1)
    (cut : ∀ q ≥ M, N (2*q) = 2*q*N q) (h : ℕ) :
    N (M * 2^h) = M^h * 2^(h*(h+1)/2) := by
  induction h with
  | zero => simp [base]
  | succ h ih =>
    have le : M ≤ M * 2^h :=
      Nat.le_mul_of_pos_right M (Nat.pow_pos (by decide))
    have tri : (h+1)*(h+1+1)/2 = (h+1) + h*(h+1)/2 := by
      rw [show (h+1)*(h+1+1) = h*(h+1)+2*(h+1) by ring]
      omega
    rw [show M * 2^(h+1) = 2 * (M * 2^h) by ring, cut _ le, ih, tri,
        pow_add (2 : ℕ) (h+1), pow_succ M, pow_succ (2 : ℕ) h]
    ring

#print axioms charge
#print axioms dyadic
end PivotTree
