import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Congruence and counting steps on the common retained binary face. -/
namespace MaskProjection

open Finset
variable {N M : Type} [Fintype N]

def entry (V : N → M → ℝ) (A : N → N → ℝ) (i j : M) :=
  ∑ h, ∑ k, V h i * A h k * V k j

theorem readWord (V : N → M → ℝ) (x : N → ℝ) (y : M → ℝ)
    (right : ∀ i, ∑ h, V h i * x h = y i) (i j : M) :
    entry V (fun h k => x h * x k) i j = y i * y j := by
  unfold entry
  rw [← right i, ← right j, Finset.sum_mul]
  refine sum_congr rfl fun h _ => ?_
  rw [Finset.mul_sum]
  exact sum_congr rfl fun k _ => by ring

theorem invisible (V : N → M → ℝ) (A B : N → N → ℝ)
    (h : ∀ i j, entry V (fun a b => A a b - B a b) i j = 0) :
    ∀ i j, entry V A i j = entry V B i j := by
  intro i j
  specialize h i j
  simp only [entry, mul_sub, sub_mul, sum_sub_distrib] at h
  exact sub_eq_zero.mp h

/-- Polarization of a symmetric form once its quadratic restriction vanishes. -/
theorem polarized (aa ab bb : ℝ) (a : aa = 0) (b : bb = 0)
    (both : aa + 2 * ab + bb = 0) : ab = 0 := by linarith

/-- Rank of a span when only a few exceptional coordinates can be
    used per generator in addition to the common list. -/
theorem spanBudget (d q r e : ℝ) (hr : 0 ≤ r)
    (small : d * e ≤ 1 / 2)
    (h : r ≤ d * (q + r * e)) : r ≤ 2 * d * q := by
  have hr' := mul_le_mul_of_nonneg_left small hr
  nlinarith

/-- Changing the negative representative within one projected class
    leaves a common loss even at a point selected separately by price. -/
theorem classGap (p : M → ℝ) (q q' : M) (m g : ℝ)
    (same : q = q') (h : p q' - m ≤ g) : p q - m ≤ g := by
  rwa [same]

/-- Correct the single-hit rows by one nonnegative product. -/
theorem shifted (d : ℝ) (h : d ≤ 1) :
    0 ≤ 1 - d ∧ (1+d) + (1-d) = 2 ∧ d + (1-d) = 1 := by
  exact ⟨by linarith, by ring, by ring⟩

#print axioms readWord
#print axioms invisible
#print axioms polarized
#print axioms spanBudget
#print axioms classGap
#print axioms shifted

end MaskProjection
