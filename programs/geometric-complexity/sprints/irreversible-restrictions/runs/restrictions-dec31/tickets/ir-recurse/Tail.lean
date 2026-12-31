import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace TailExtension
open Finset

/-- A local dimension count with three banks of u positions. The last
    premise is the parameter cost after normalizing a basis of E. -/
theorem three_banks {J : Type} [Fintype J]
    (u e : ℝ) (k t : J → ℝ)
    (he : 0 ≤ e) (hu : e ≤ u)
    (pos : ∀ j, 0 ≤ t j) (sub : ∀ j, t j ≤ k j)
    (cap : ∀ j, 4 * k j ≤ u) (total : ∑ j, k j ≤ 3 * u)
    (cost : ∑ j, t j * (u - e - (k j - t j)) ≤ e * (u - e)) :
    ∑ j, t j ≤ 4 * e := by
  have h1 : ∑ j, t j * (k j - t j) ≤ u / 4 * ∑ j, t j := by
    rw [Finset.mul_sum]
    exact sum_le_sum fun j _ => by
      rw [mul_comm (u / 4)]
      exact mul_le_mul_of_nonneg_left (by linarith [pos j, cap j]) (pos j)
  have h2 : ∑ j, t j * (k j - t j) ≤ u / 4 * ((∑ j, k j) - ∑ j, t j) := by
    rw [← sum_sub_distrib, Finset.mul_sum]
    exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_right
      (by linarith [sub j, cap j]) (sub_nonneg.mpr (sub j))
  have eq : ∑ j, t j * (u - e - (k j - t j)) =
      (∑ j, t j) * (u - e) - ∑ j, t j * (k j - t j) := by
    simp_rw [mul_sub (t _) (u - e)]
    rw [sum_sub_distrib, sum_mul]
  rw [eq] at cost
  have small : ∑ j, t j ≤ 3 * u := (sum_le_sum fun j _ => sub j).trans total
  classical
  by_contra! h
  have up : 0 < u := by linarith
  have ep : e < u := by linarith
  rcases le_total (2 * e) u with low | high
  · have a : 0 < u * ((∑ j, t j) - 2 * e) :=
      mul_pos up (by linarith)
    have b : 0 ≤ (u - 2 * e) * ((∑ j, t j) - e) :=
      mul_nonneg (sub_nonneg.mpr low) (by linarith)
    nlinarith
  · have a : 0 < (u - e) * ((∑ j, t j) - 2 * u) :=
      mul_pos (sub_pos.mpr ep) (by linarith)
    have b : 0 ≤ u * (3 * u - ∑ j, k j) :=
      mul_nonneg up.le (sub_nonneg.mpr total)
    have c : 0 ≤ u * ((∑ j, t j) - 4 * e) :=
      mul_nonneg up.le (by linarith)
    have d : 0 ≤ u * (2 * e - u) := mul_nonneg up.le (sub_nonneg.mpr high)
    have g : 0 ≤ u * (u - e) := mul_nonneg up.le (sub_nonneg.mpr hu)
    have f : 0 ≤ (u - e)^2 := sq_nonneg _
    nlinarith

/-- The tail rank cancels from the small-eigenvalue estimate. -/
theorem cancellation (h b s loss extra positive large : ℝ)
    (hh : 0 ≤ h) (hL : 32 * loss ≤ h) (hE : 32 * extra ≤ h)
    (hr : s + 2*h - loss - 2*extra ≤ positive)
    (hl : large ≤ s + h + 4*loss + 3*extra) (hb : positive = b + large) :
    h ≤ 2*b := by linarith

#print axioms three_banks
#print axioms cancellation
end TailExtension
