import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace MarginVote
open Finset

/-- A marked mass is tied with the yes class in the first test.
The residual error can be paid once after averaging. -/
theorem split (z a b X Y e : ℝ) (lo : 0 ≤ z) (hi : z ≤ 1)
    (hx : (1-z)*a-e ≤ X) (hy : z*b-e ≤ Y) :
    min a b / 2 - e ≤ (X + Y)/2 := by
  have u := mul_le_mul_of_nonneg_left (min_le_left a b) (sub_nonneg.mpr hi)
  have v := mul_le_mul_of_nonneg_left (min_le_right a b) lo
  linarith only [hx, hy, u, v]

/-- Clipping the interval where one marker is absent. -/
theorem missing (x y h : ℝ) (gap : y-x = h) : h ≤ |x|+|y| := by
  linarith only [gap, neg_le_abs x, le_abs_self y]

/-- Missing positions use each cumulative endpoint at most twice. -/
theorem sumMissing (L : ℕ) (A : Finset ℕ)
    (inside : A ⊆ range L) (d : ℕ → ℝ) (h : ℝ)
    (gap : ∀ i ∈ A, d (i+1) - d i = h) :
    (A.card : ℝ)*h ≤ 2 * ∑ i ∈ range (L+1), |d i| := by
  have he : ∑ _i ∈ A, h ≤ ∑ i ∈ A, (|d i| + |d (i+1)|) :=
    sum_le_sum (fun i hi => missing _ _ h (gap i hi))
  rw [sum_add_distrib, sum_const, nsmul_eq_mul] at he
  have h0 : A ⊆ range (L+1) := fun i hi =>
    mem_range.mpr (Nat.lt_succ_of_lt (mem_range.mp (inside hi)))
  have h1 : A.image (fun i => i+1) ⊆ range (L+1) := by
    intro j hj
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
    exact mem_range.mpr (Nat.succ_lt_succ (mem_range.mp (inside hi)))
  have l := sum_le_sum_of_subset_of_nonneg (f := fun i => |d i|) h0
      (fun i _ _ => abs_nonneg _)
  have r := sum_le_sum_of_subset_of_nonneg (f := fun i => |d i|) h1
      (fun i _ _ => abs_nonneg _)
  rw [sum_image (fun i _ j _ e => Nat.succ.inj e)] at r
  linarith only [he, l, r]

/-- The two orderings charge opposite positive parts. -/
theorem opposite (d : ℝ) : max d 0 + max (-d) 0 = |d| := by
  rcases le_total d 0 with h|h
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), abs_of_nonpos h, zero_add]
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), abs_of_nonneg h, add_zero]

#print axioms split
#print axioms missing
#print axioms sumMissing
#print axioms opposite

end MarginVote
