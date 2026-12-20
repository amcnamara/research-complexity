import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! No dependence on Schmidt rank or a minimum eigenvalue.
The arrays A, B, E denote squared magnitudes, not amplitudes. -/
namespace ReceiverReview
open Finset
variable {ι : Type*} [Fintype ι]

theorem entry (x y B A E t : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ha : 0 ≤ A) (hb : 0 ≤ B) (he : 0 ≤ E) (ht : 0 ≤ t)
    (error : x*B ≤ 2*E + 2*y*A) :
    (if x ≤ t*y ∨ y ≤ t*x then x*B else 0) ≤ 2*E + t*(y*B) + 2*t*(x*A) := by
  have h₁ := mul_nonneg ht (mul_nonneg hy hb)
  have h₂ := mul_nonneg ht (mul_nonneg hx ha)
  split
  · rename_i h
    rcases h with h | h
    · linarith only [mul_le_mul_of_nonneg_right h hb, h₂, he]
    · linarith only [mul_le_mul_of_nonneg_right h ha, h₁, error]
  · linarith only [h₁,h₂,he]

theorem rows (p : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (A : ι → ι → ℝ) (row : ∀ i, ∑ j, A i j ≤ 1) :
    ∑ i, ∑ j, p i * A i j ≤ 1 := by
  simp_rw [← mul_sum]
  apply le_trans _ total.le
  exact sum_le_sum (fun i _ => mul_le_of_le_one_right (hp i) (row i))

theorem far (p : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (total : ∑ i, p i = 1)
    (A B E : ι → ι → ℝ) (ha : ∀ i k, 0 ≤ A i k)
    (hb : ∀ k i, 0 ≤ B k i) (he : ∀ k i, 0 ≤ E k i)
    (ra : ∀ i, ∑ k, A i k ≤ 1) (rb : ∀ k, ∑ i, B k i ≤ 1)
    (t : ℝ) (ht : 0 ≤ t)
    (err : ∀ k i, p i*B k i ≤ 2*E k i + 2*p k*A i k) :
    (∑ k, ∑ i, if p i ≤ t*p k ∨ p k ≤ t*p i then p i*B k i else 0) ≤
      2*(∑ k, ∑ i, E k i) + 3*t := by
  have h := sum_le_sum (s := univ) fun k _ => sum_le_sum (s := univ) fun i _ =>
    entry (p i) (p k) (B k i) (A i k) (E k i) t (hp i) (hp k)
      (ha i k) (hb k i) (he k i) ht (err k i)
  simp only [sum_add_distrib, ← mul_sum] at h
  have a := rows p hp total A ra
  have b := rows p hp total B rb
  rw [sum_comm] at a
  simp only [← mul_sum] at a b
  linarith only [h, mul_le_mul_of_nonneg_left a ht, mul_le_mul_of_nonneg_left b ht]

#print axioms ReceiverReview.far
end ReceiverReview
