import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace CylinderCost
open Finset

/-- Retained active mass h is at most the unconditional chance w of
a good row, whereas z is the least coarse probability. -/
theorem mass {I : Type} [Fintype I] (p h w z : I → ℝ)
    (c s : ℝ) (hs : 0 ≤ s) (hc : 0 ≤ c)
    (hp : ∀ i, 0 ≤ p i) (hn : ∀ i, 0 ≤ h i)
    (total : ∑ i, p i = 1)
    (dom : ∀ i, h i ≤ w i) (floor : ∀ i, s*w i ≤ z i)
    (hmean : c ≤ ∑ i, p i * h i) :
    s*c^2 ≤ ∑ i, p i * (h i * z i) := by
  calc
    _ ≤ s * (2*c*(∑ i, p i * h i) - c^2 * (∑ i, p i)) := by
      rw [total]
      apply mul_le_mul_of_nonneg_left _ hs
      nlinarith
    _ ≤ _ := by
      rw [mul_sum, mul_sum, ← sum_sub_distrib, mul_sum]
      apply sum_le_sum
      intro i _
      have h1 := (mul_le_mul_of_nonneg_left (dom i) hs).trans (floor i)
      have h2 := mul_le_mul_of_nonneg_left h1 (hn i)
      have h3 := mul_nonneg hs (sq_nonneg (h i - c))
      have h4 : s*(2*c*h i - c^2) ≤ h i*z i := by linarith
      linarith only [mul_le_mul_of_nonneg_left h4 (hp i)]

/-- Compare each component at the same product reference.
dU, dR, dQ are the three mean divergences times overlap.
h = entropy of the target label, b = entropy cost of a split. -/
theorem cost (dU dR dQ a h b m err tc gap logK : ℝ)
    (hu : dU ≤ tc + b + h)
    (hr : dR ≤ err + b)
    (hq : dQ ≤ b + h)
    (hg : m * gap ≤ 2*dU + dR + dQ + a * logK)
    (ha : a ≤ 1) (hk : 0 ≤ logK)
    (ht : 4*tc ≤ m*gap) :
    m*gap/2 - 4*b ≤ logK + 3*h + err := by
  linarith [mul_le_mul_of_nonneg_right ha hk]

/-- Either the reference or its difference from the local table
has a large alternating log sum. -/
theorem gap (z a b : ℝ) (h : b ≤ |z|) :
    b/2 ≤ |a| ∨ b/2 ≤ |z-a| := by
  have t := abs_add a (z-a)
  rw [show a+(z-a) = z by ring] at t
  by_cases hm : b/2 ≤ |a|
  · exact Or.inl hm
  · exact Or.inr (by linarith)

#print axioms mass
#print axioms cost
#print axioms gap
end CylinderCost
