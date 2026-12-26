import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrbitGame

open Finset

/-- The quadratic penalty flattens the curvature in each exchange. -/
theorem curvature (x y d slope t : ℝ) :
    (d + t*slope)^2 + ((x+t)*(1-x-t) + (y-t)*(1-y+t))/2 =
    d^2 + (x*(1-x) + y*(1-y))/2 + t*(2*d*slope + y-x) +
      t^2*(slope^2-1) := by
  ring

theorem selectEnd (a b c t₁ t₂ : ℝ) (hc : c ≤ 0) (h₁ : t₁ < 0) (h₂ : 0 < t₂) :
    a+t₁*b+t₁^2*c ≤ a ∨ a+t₂*b+t₂^2*c ≤ a := by
  rcases le_total 0 b with h|h
  · left
    linarith only [mul_nonpos_of_nonpos_of_nonneg h₁.le h,
      mul_nonpos_of_nonneg_of_nonpos (sq_nonneg t₁) hc]
  · right
    linarith only [mul_nonpos_of_nonneg_of_nonpos h₂.le h,
      mul_nonpos_of_nonneg_of_nonpos (sq_nonneg t₂) hc]

/-- The two populations each have scaled mass K. -/
theorem initial {ι : Type*} (s : Finset ι) (x : ι → ℝ) (K : ℝ)
    (h : ∑ i ∈ s, x i = 2*K) :
    (∑ i ∈ s, x i * (1 - x i))/2 ≤ K := by
  have u : ∑ i ∈ s, x i * (1 - x i) ≤ ∑ i ∈ s, x i := by
    apply sum_le_sum
    intro i _
    nlinarith [sq_nonneg (x i)]
  linarith

/-- Young's inequality applied to the positive part after rounding. -/
theorem step (x y b : ℝ) (hb : 0 < b) :
    2*b*(max x 0 - max y 0) ≤ (x-y)^2 + b^2 := by
  have h : max x 0 - max y 0 ≤ |x-y| := by
    rw [sub_le_iff_le_add]
    apply max_le
    · linarith [le_abs_self (x-y), le_max_left y (0 : ℝ)]
    · exact add_nonneg (abs_nonneg _) (le_max_right _ _)
  have e := mul_le_mul_of_nonneg_left h (by linarith : 0 ≤ 2*b)
  have q := sq_nonneg (|x-y| - b)
  nlinarith [sq_abs (x-y)]

/-- An arbitrary finite weighted family of columns. Use b = 1 / sqrt K
    after dividing the discrepancies by K. -/
theorem aggregate {ι : Type*} (s : Finset ι) (x y w : ι → ℝ) (b : ℝ)
    (hb : 0 < b) (hw : ∀ i ∈ s, 0 ≤ w i)
    (h : ∑ i ∈ s, w i * (x i-y i)^2 ≤ (∑ i ∈ s, w i) * b^2) :
    (∑ i ∈ s, w i * max (x i) 0) - (∑ i ∈ s, w i * max (y i) 0)
      ≤ (∑ i ∈ s, w i) * b := by
  have p : ∀ i ∈ s, 2*b*(w i*max (x i) 0 - w i*max (y i) 0) ≤
      w i*(x i-y i)^2 + w i*b^2 := by
    intro i hi
    linarith only [mul_le_mul_of_nonneg_left (step (x i) (y i) b hb) (hw i hi)]
  have q := sum_le_sum p
  rw [← mul_sum, sum_sub_distrib, sum_add_distrib, ← sum_mul] at q
  apply le_of_mul_le_mul_left _ (show 0 < 2*b by linarith)
  linarith only [q, h]

#print axioms curvature
#print axioms selectEnd
#print axioms initial
#print axioms step
#print axioms aggregate

end OrbitGame
