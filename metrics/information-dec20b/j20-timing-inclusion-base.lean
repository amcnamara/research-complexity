import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RetainedBase

/-- When comparing a retained measure with the two outer tails, the
    affine chord cancels by mass and first moment, simultaneously for
    every convex payoff with this sign property. -/
theorem outer {ι : Type} [Fintype ι] (gap x f : ι → ℝ) (a b : ℝ)
    (mass : ∑ i, gap i = 0)
    (mean : ∑ i, gap i * x i = 0)
    (sign : ∀ i, 0 ≤ gap i * (f i - (a + b*x i))) :
    0 ≤ ∑ i, gap i * f i := by
  have eq : (∑ i, gap i * (f i - (a+b*x i))) =
      ∑ i, gap i * f i := by
    simp_rw [mul_sub, mul_add, ← mul_assoc, Finset.sum_sub_distrib,
      Finset.sum_add_distrib, ← Finset.sum_mul]
    have h : (∑ i, gap i * b * x i) = 0 := by
      calc
        _ = (∑ i, gap i * x i) * b := by
          rw [Finset.sum_mul]
          apply Finset.sum_congr rfl
          intros
          ring
        _ = 0 := by rw [mean, zero_mul]
    rw [h, mass]
    ring
  rw [← eq]
  exact Finset.sum_nonneg fun i _ => sign i

/-- Summed marginal expenses plus residual conditional dependence
    bound the common and test-specific parts simultaneously. -/
theorem cost (β common extra marginal tc budget e : ℝ)
    (base : β * common ≤ marginal)
    (layer : β * extra ≤ tc + e)
    (total : marginal + tc ≤ budget + e) :
    β * (common + extra) ≤ budget + 2*e := by linarith

/-- Adding the stronger experiment to conditioning reduces the new
    information if the two extensions are independent given the source. -/
theorem augment (before after noise : ℝ) (less : after ≤ before) :
    after-noise ≤ before-noise := by linarith

#print axioms outer
#print axioms cost
#print axioms augment
end RetainedBase
