import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two outward derivatives and the post-maximum influences in product.md. -/
namespace AncestorWall

open Finset

def defect (m t : ℝ) := max 0 t - m * t

theorem defect_nonneg {m : ℝ} (lo : 0 ≤ m) (hi : m ≤ 1) (t : ℝ) :
    0 ≤ defect m t := by
  unfold defect
  apply sub_nonneg.mpr
  rcases le_total 0 t with h | h
  · exact (mul_le_of_le_one_left h hi).trans (le_max_right _ _)
  · exact (mul_nonpos_of_nonneg_of_nonpos lo h).trans (le_max_left _ _)

theorem opposite (m t : ℝ) : defect m t + defect m (-t) = |t| := by
  unfold defect
  rcases le_total 0 t with h | h
  · rw [max_eq_right h, max_eq_left (neg_nonpos.mpr h), abs_of_nonneg h]
    ring
  · rw [max_eq_left h, max_eq_right (neg_nonneg.mpr h), abs_of_nonpos h]
    ring

variable {ι : Type} [Fintype ι]

/-- r and z denote sums of two outward derivatives. A has target row first. -/
theorem wall_identity (A : ι → ι → ℝ) (r z c m L : ι → ℝ)
    (forward : ∀ i, z i = ∑ j, A i j * r j)
    (backward : ∀ j, L j = c j + ∑ i, A i j * m i * L i) :
    (∑ j, c j * r j) = ∑ i, L i * (r i - m i * z i) := by
  have hb (j : ι) : c j * r j =
      L j * r j - ∑ i, L i * (m i * (A i j * r j)) := by
    have eq : c j = L j - ∑ i, A i j * m i * L i := by
      linarith [backward j]
    rw [eq, sub_mul, sum_mul]
    congr 1
    exact sum_congr rfl (fun i _ => by ring)
  simp_rw [hb, forward, mul_sub, mul_sum]
  rw [sum_sub_distrib, sum_sub_distrib, sum_comm (f := fun j i => L i * (m i * (A i j * r j)))]

/-- A convex response forbids a negative isolated comparison, including
    any choices on comparisons persistently tied along the line. -/
theorem isolated (A : ι → ι → ℝ) (r z c m L : ι → ℝ)
    (forward : ∀ i, z i = ∑ j, A i j * r j)
    (backward : ∀ j, L j = c j + ∑ i, A i j * m i * L i)
    (convex : 0 ≤ ∑ j, c j * r j)
    (k : ι) (t : ℝ) (ht : t ≠ 0)
    (other : ∀ i, i ≠ k → r i = m i * z i)
    (one : r k - m k * z k = defect (m k) t + defect (m k) (-t)) :
    0 ≤ L k := by
  rw [wall_identity A r z c m L forward backward,
      sum_eq_single k, one, opposite] at convex
  · exact nonneg_of_mul_nonneg_left convex (abs_pos.mpr ht)
  · intro i _ hi
    rw [other i hi, sub_self, mul_zero]
  · simp

#print axioms defect_nonneg
#print axioms opposite
#print axioms wall_identity
#print axioms isolated
end AncestorWall
