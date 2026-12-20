import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TiltCheck
open Finset

/-- Residue of the affine term, with every remaining contribution even. -/
theorem parity (a t b j : ℤ) (hb : a = 2*j+b) (h : b=0 ∨ b=1) (u : ℤ) :
    ∃ v : ℤ, b + (1-2*b)*(t-a) + 2*u = t + 2*v := by
  rcases h with rfl|rfl
  · refine ⟨u-j, ?_⟩
    rw [hb]
    ring
  · refine ⟨u+j+1-t, ?_⟩
    rw [hb]
    ring

/-- The common mass of the two laws after thinning is at least
    the acceptance probability. -/
theorem accept {I : Type*} (s : Finset I) (p q : I → ℝ) (b : ℝ)
    (hq : ∀ i ∈ s, 0 ≤ q i) (hb : b ≤ 1)
    (h : ∀ i ∈ s, b * q i ≤ p i) (hs : ∑ i ∈ s, q i = 1) :
    b ≤ ∑ i ∈ s, min (p i) (q i) := by
  calc
    b = ∑ i ∈ s, b * q i := by rw [← mul_sum, hs, mul_one]
    _ ≤ _ := sum_le_sum fun i hi => le_min (h i hi)
      (mul_le_of_le_one_left (hq i hi) hb)

/-- The centered log ratio pays the symmetrized KL from total variation.
    Apply to u = p-q and x = log(p/q), with radius half its range. -/
theorem centered {I : Type*} (s : Finset I) (u x : I → ℝ) (c r : ℝ)
    (hu : ∑ i ∈ s, u i = 0) (hx : ∀ i ∈ s, |x i - c| ≤ r) :
    ∑ i ∈ s, u i * x i ≤ (∑ i ∈ s, |u i|) * r := by
  calc
    _ = ∑ i ∈ s, u i * (x i - c) := by
      simp_rw [mul_sub]
      rw [sum_sub_distrib, ← sum_mul, hu, zero_mul, sub_zero]
    _ ≤ _ := by
      rw [sum_mul]
      apply sum_le_sum
      intro i hi
      apply (le_abs_self _).trans
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hx i hi) (abs_nonneg _)

#print axioms parity
#print axioms accept
#print axioms centered
end TiltCheck
