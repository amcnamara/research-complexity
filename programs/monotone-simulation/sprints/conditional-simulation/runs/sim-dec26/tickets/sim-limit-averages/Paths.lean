import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonPaths

open Finset

/-- A tag increasing along each path cannot cover two opposing tests. -/
theorem twoTests {ι : Type*} (s : Finset ι) (p lo hi : ι → ℝ) (prob : ∑ i ∈ s, p i = 1)
    (pos : ∀ i ∈ s, 0 ≤ p i) (nested : ∀ i ∈ s, lo i ≤ hi i) :
    1 ≤ (1 - ∑ i ∈ s, p i * lo i) + (1 - ∑ i ∈ s, p i * (1 - hi i)) := by
  have h : (∑ i ∈ s, p i * lo i) ≤ ∑ i ∈ s, p i * hi i :=
    sum_le_sum (fun i hi' => mul_le_mul_of_nonneg_left (nested i hi') (pos i hi'))
  simp_rw [mul_sub, mul_one, sum_sub_distrib, prob]
  linarith

/-- A score guarantee on successful samples passes to expectation with
    additive loss equal to the combined failure probability. -/
theorem goodMean {ι : Type*} (s : Finset ι) (p err score : ι → ℝ) (g : ℝ)
    (prob : ∑ i ∈ s, p i = 1) (pos : ∀ i ∈ s, 0 ≤ p i)
    (ok : ∀ i ∈ s, g ≤ score i + err i) :
    g - ∑ i ∈ s, p i * err i ≤ ∑ i ∈ s, p i * score i := by
  have h := sum_le_sum (s := s) (fun i hi =>
    mul_le_mul_of_nonneg_left (ok i hi) (pos i hi))
  simp_rw [mul_add, sum_add_distrib, ← sum_mul, prob, one_mul] at h
  linarith

/-- Two independent population samples incur at most one absolute
    discrepancy each before taking a selected positive difference. -/
theorem twoErrors (y n yp np a b : ℝ)
    (hy : |yp - y| ≤ a) (hn : |np - n| ≤ b) :
    max (yp - np) 0 ≤ max (y - n) 0 + a + b := by
  have he := (abs_le.mp hy).2
  have hf := (abs_le.mp hn).1
  have ha := (abs_nonneg _).trans hy
  have hb := (abs_nonneg _).trans hn
  apply max_le
  · linarith only [he, hf, le_max_left (y-n) (0 : ℝ)]
  · linarith only [ha, hb, le_max_right (y-n) (0 : ℝ)]

#print axioms twoTests
#print axioms goodMean
#print axioms twoErrors

end CommonPaths
