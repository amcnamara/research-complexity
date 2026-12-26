import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ClippedCuts

/-- Two substitutions in a common table. -/
theorem twoCuts {L M R : Type*} (P : L → M → R → ℝ)
    (x x' : L) (y : M) (z z' : R) (e : ℝ)
    (hx : ∀ w, |P x y w - P x' y w| ≤ e)
    (hz : ∀ u, |P u y z - P u y z'| ≤ e) :
    |P x y z - P x' y z'| ≤ 2*e := by
  have h := abs_sub_le (P x y z) (P x' y z) (P x' y z')
  linarith [hx z, hz x']

/-- Bessel sums on both sides of the harmonic contraction, after
    rescaling the two factors to have norm one. -/
theorem degreeSum {I : Type*} (s : Finset I) (u v w : I → ℝ)
    (hu : ∑ i ∈ s, (u i)^2 ≤ 1) (hv : ∑ i ∈ s, (v i)^2 ≤ 1)
    (C : ℝ) (hc : 0 ≤ C) (hw : ∀ i ∈ s, w i ≤ C) :
    ∑ i ∈ s, w i * |u i| * |v i| ≤ C := by
  have h : ∀ i ∈ s, 2*(w i * |u i| * |v i|) ≤ C*((u i)^2+(v i)^2) := by
    intro i hi
    have h₁ : 2*(|u i| * |v i|) ≤ (u i)^2+(v i)^2 := by
      nlinarith [sq_nonneg (|u i| - |v i|), sq_abs (u i), sq_abs (v i)]
    have h₂ := mul_le_mul_of_nonneg_right (hw i hi)
      (mul_nonneg (abs_nonneg (u i)) (abs_nonneg (v i)))
    linarith [mul_le_mul_of_nonneg_left h₁ hc]
  have H := Finset.sum_le_sum h
  rw [← Finset.mul_sum, ← Finset.mul_sum, Finset.sum_add_distrib] at H
  linarith [mul_le_mul_of_nonneg_left hu hc, mul_le_mul_of_nonneg_left hv hc]

theorem forcedGap (d e t f : ℝ) (h : 0.30 < d)
    (bound : d ≤ 2*e + 8*(1/1000) + t + f)
    (he : e ≤ 1/40) (ht : t ≤ 0.027) :
    0.21 < f := by
  linarith

#print axioms twoCuts
#print axioms degreeSum
#print axioms forcedGap
end ClippedCuts
