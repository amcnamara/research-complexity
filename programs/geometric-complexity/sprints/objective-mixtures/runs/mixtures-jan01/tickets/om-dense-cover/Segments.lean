import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace DenseCover.Segments

/-- Projection of a convex representation after renormalization of
    the mass in a prescribed block. -/
theorem normalize {I : Type} [Fintype I] (p m f : I → ℝ) (b e : ℝ)
    (he : 0 < e) (hp : ∀ i, 0 ≤ p i) (hm : ∀ i, 0 ≤ m i)
    (ht : ∑ i, p i*m i = e)
    (hf : ∑ i, p i*m i*f i = e*b) :
    (∀ i, 0 ≤ p i*m i/e) ∧
    (∑ i, p i*m i/e) = 1 ∧
    (∑ i, p i*m i/e * f i) = b := by
  refine ⟨fun i => div_nonneg (mul_nonneg (hp i) (hm i)) he.le, ?_, ?_⟩
  · simp only [div_eq_mul_inv, ← Finset.sum_mul, ht, mul_inv_cancel₀ he.ne']
  · simp only [div_mul_eq_mul_div]
    simp only [div_eq_mul_inv, ← Finset.sum_mul, hf]
    rw [mul_comm e b, mul_assoc, mul_inv_cancel₀ he.ne', mul_one]

/-- Apply to the values of a linear form exposing b on the projected cell.
    Every term with positive weight projects to the same exposed vertex. -/
theorem expose {I : Type} [Fintype I] (a f : I → ℝ) (b : ℝ)
    (ha : ∀ i, 0 ≤ a i) (ht : ∑ i, a i = 1)
    (hf : ∀ i, 0 < a i → f i ≤ b) (he : ∑ i, a i * f i = b)
    (j : I) (hj : 0 < a j) : f j = b := by
  have all : ∀ i, 0 ≤ a i * (b-f i) := by
    intro i
    rcases (ha i).eq_or_lt with h|h
    · rw [← h, zero_mul]
    · exact mul_nonneg h.le (sub_nonneg.mpr (hf i h))
  have hj' := Finset.single_le_sum (f := fun i => a i * (b-f i))
    (s := Finset.univ) (fun i _ => all i) (Finset.mem_univ j)
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, ht, he] at hj'
  exact le_antisymm (hf j hj) (le_of_mul_le_mul_left (by linarith) hj)

/-- Both the fixed-anchor comparison and the omitted-block test
    reduce to cancellation of the unchanged contribution. -/
theorem compare (v w p t a : ℝ) (ht : 0 < t) (hp : p = a)
    (h : a + t*w ≤ p + t*v) : w ≤ v := by
  exact le_of_mul_le_mul_left (by linarith) ht

theorem indispensable (m X Y v w t : ℝ) (ht : 0 < t) (hv : v < w)
    (h : m*X+t*w ≤ m*Y+t*v) : m ≠ 0 := by
  intro hm
  rw [hm, zero_mul, zero_mul, zero_add, zero_add] at h
  exact (not_lt.mpr h) (mul_lt_mul_of_pos_left hv ht)

/-- A nonpure conditioned vertex already uses the two allowed atoms. -/
theorem no_extra (r anchors total : ℕ) (hr : 2 ≤ r)
    (hs : r+anchors ≤ total) (ht : total ≤ 2) :
    anchors = 0 ∧ r = 2 := by
  constructor <;> omega

#print axioms normalize
#print axioms expose
#print axioms compare
#print axioms indispensable
#print axioms no_extra
end DenseCover.Segments
