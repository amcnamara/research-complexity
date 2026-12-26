import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace RowCovers

open Finset

/-- h is the number of remaining row slots beyond the live variables. -/
theorem budget (h : ℕ) : 1 + 2*h < 2^(h+1) := by
  induction h with
  | zero => decide
  | succ h ih =>
    rw [pow_succ]
    omega

/-- Some exponent lies in the gap rule's range even after previous deletions. -/
theorem affordable {ι : Type*} (U : Finset ι) (h : ℕ) (e : ι → ℕ)
    (live : U.Nonempty)
    (total : ∑ i ∈ U, e i ≤ U.card + 2*h) :
    ∃ i ∈ U, e i < 2^(h+1) := by
  by_contra bad
  have huge : ∀ i ∈ U, 2^(h+1) ≤ e i := by
    intro i hi
    exact le_of_not_gt fun E => bad ⟨i, hi, E⟩
  have low : U.card * 2^(h+1) ≤ ∑ i ∈ U, e i := by
    simpa only [sum_const, smul_eq_mul] using sum_le_sum huge
  have hc : 1 ≤ U.card := card_pos.mpr live
  have slack := Nat.mul_le_mul_right (2*h) hc
  have small := Nat.mul_lt_mul_of_pos_left (budget h) (card_pos.mpr live)
  rw [Nat.mul_add, Nat.mul_one] at small
  omega

/-- A vanishing moment on a nonnegative test that is positive at zero
cannot match the uniform sum scaled by a nonzero signed cell mass. -/
theorem firstGap (g b : ℕ) (mass : ℝ) (w f : ℕ → ℝ)
    (hg : 0 < g) (hm : mass ≠ 0)
    (support : ∀ x < b, w x = 0)
    (test : ∀ x < g, b ≤ x → f x = 0)
    (positive : 0 < f 0) (nn : ∀ x < g, 0 ≤ f x)
    (moment : ∑ x ∈ range g, w x * f x = mass * ∑ x ∈ range g, f x) :
    False := by
  have pos : 0 < ∑ x ∈ range g, f x := by
    apply sum_pos'
    · exact fun x hx => nn x (mem_range.mp hx)
    · exact ⟨0, mem_range.mpr hg, positive⟩
  have zero : ∑ x ∈ range g, w x * f x = 0 := by
    apply sum_eq_zero
    intro x hx
    by_cases lt : x < b
    · rw [support x lt, zero_mul]
    · rw [test x (mem_range.mp hx) (le_of_not_gt lt), mul_zero]
  exact (mul_ne_zero hm pos.ne') (moment.symm.trans zero)

#print axioms affordable
#print axioms firstGap
end RowCovers
