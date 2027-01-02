import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace DisjointCopies

/-- One isolated wrong-bit tag determines the sign of its row.
    The copy contributions have already been oriented to be positive. -/
theorem isolated (r z : ℝ) (hz : 0 ≤ z) (h : r + z = 0) : r ≤ 0 := by
  linarith

/-- Flipping the bit equations gives a balance with absolute coefficients. -/
theorem row_abs (e a m : ℝ) (hs : e = 1 ∨ e = -1) (hm : 0 ≤ m)
    (h : e*a*m ≤ 0) : e*a*m = -|a| * m := by
  rcases eq_or_lt_of_le hm with h0 | h0
  · rw [← h0]
    simp
  · have hab : e*a ≤ 0 := le_of_mul_le_mul_right (by simpa using h) h0
    rcases hs with h1 | h1
    · rw [h1, one_mul] at hab ⊢
      rw [abs_of_nonpos hab, neg_neg]
    · rw [h1, neg_one_mul] at hab ⊢
      rw [abs_of_nonneg (by linarith : 0 ≤ a)]

theorem copy_abs (e a m : ℝ) (hs : e = 1 ∨ e = -1) (hm : 0 ≤ m)
    (h : 0 ≤ e*a*m) : e*a*m = |a| * m := by
  have hc := row_abs e (-a) m hs hm (by linarith)
  rw [abs_neg] at hc
  linarith

/-- A zero signed sum with strictly positive weights kills all row masses. -/
theorem vanish {ι : Type} (I : Finset ι) (a d : ι → ℝ)
    (hd : ∀ i ∈ I, 0 < d i) (h : ∑ i ∈ I, |a i| * d i = 0) :
    ∀ i ∈ I, a i = 0 := by
  have h0 := (sum_eq_zero_iff_of_nonneg
    (fun i hi => mul_nonneg (abs_nonneg (a i)) (hd i hi).le)).mp h
  intro i hi
  exact abs_eq_zero.mp ((mul_eq_zero.mp (h0 i hi)).resolve_right (hd i hi).ne')

/-- Transpose the bit equations and annihilate every row, even with
    negative loss coefficients and different changes at each copy. -/
theorem no_rows {ι κ β : Type} (I : Finset ι) (J : Finset κ) (B : Finset β)
    (a : ι → ℝ) (b : κ → ℝ) (m : ι → β → ℝ) (p : κ → β → ℝ)
    (c : β → ℝ)
    (hrow : ∀ i ∈ I, 0 < ∑ t ∈ B, c t * m i t)
    (hcopy : ∀ j ∈ J, ∑ t ∈ B, c t * p j t = 0)
    (hb : ∀ t ∈ B, ∑ i ∈ I, |a i| * m i t = ∑ j ∈ J, |b j| * p j t) :
    ∀ i ∈ I, a i = 0 := by
  apply vanish I a (fun i => ∑ t ∈ B, c t * m i t) hrow
  calc
    _ = ∑ t ∈ B, c t * ∑ i ∈ I, |a i| * m i t := by
      simp only [mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro t _
      apply sum_congr rfl
      intro i _
      ring
    _ = ∑ t ∈ B, c t * ∑ j ∈ J, |b j| * p j t :=
      sum_congr rfl fun t ht => by rw [hb t ht]
    _ = ∑ j ∈ J, |b j| * ∑ t ∈ B, c t * p j t := by
      simp only [mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro t _
      ring
    _ = 0 := sum_eq_zero fun j hj => by rw [hcopy j hj, mul_zero]

#print axioms isolated
#print axioms row_abs
#print axioms copy_abs
#print axioms no_rows
end DisjointCopies
