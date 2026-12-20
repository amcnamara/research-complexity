import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GeneratedSigns
open Finset

/-- The first-letter relative mass y differs little from 1.
    Dividing the full suffix likelihood x by y controls the next suffix. -/
theorem normalizeSuffix (x y d : ℝ) (hd : d ≤ 1/2)
    (hx : |x-1| ≤ d) (hy : |y-1| ≤ d) :
    |x/y-1| ≤ 4*d := by
  have hd0 := le_trans (abs_nonneg _) hx
  have hy' : 1/2 ≤ y := by linarith [(abs_le.mp hy).1]
  have ypos : 0 < y := by linarith
  rw [abs_le, le_sub_iff_add_le, sub_le_iff_le_add, le_div_iff₀ ypos,
    div_le_iff₀ ypos]
  constructor
  · nlinarith [(abs_le.mp hy).2, (abs_le.mp hx).1]
  · nlinarith [(abs_le.mp hy).1, (abs_le.mp hx).2]

/-- Decomposing a posterior into a mixture of vertices preserves each
    unnormalized coordinate after paying the current letter probability. -/
theorem split {ι : Type*} (I : Finset ι) (w v : ι → ℝ) (a p : ℝ)
    (hp : p ≠ 0) (h : ∑ i ∈ I, w i * v i = a / p) :
    ∑ i ∈ I, p * w i * v i = a := by
  simp_rw [mul_assoc]
  rw [← mul_sum, h, mul_div_cancel₀ _ hp]

/-- Endpoint conditional variance v has mean at least 3/4 and second moment
    at most 4 after division by the segment length. -/
theorem manyEndpoints {ι : Type*} (I : Finset ι) (p v : ι → ℝ)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hn : ∑ i ∈ I, p i = 1)
    (hmean : 3/4 ≤ ∑ i ∈ I, p i * v i)
    (hsq : ∑ i ∈ I, p i * (v i)^2 ≤ 4) :
    1/16 ≤ ∑ i ∈ I, p i * (if 1/4 ≤ v i then 1 else 0) := by
  have ha : ∑ i ∈ I, p i * v i ≤
      ∑ i ∈ I, (p i/4 + p i * (v i)^2 / 16 + 4 * (p i *
        (if 1/4 ≤ v i then 1 else 0))) := by
    apply sum_le_sum
    intro i hi
    have h := hp i hi
    split
    · nlinarith [mul_nonneg h (sq_nonneg (v i-8))]
    · nlinarith [mul_nonneg h (sq_nonneg (v i))]
  simp only [sum_add_distrib, div_eq_mul_inv, ← sum_mul, ← mul_sum, hn] at ha
  linarith

#print axioms normalizeSuffix
#print axioms split
#print axioms manyEndpoints
end GeneratedSigns
