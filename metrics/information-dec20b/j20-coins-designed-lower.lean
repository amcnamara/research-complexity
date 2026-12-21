import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DesignedLower
open Finset

/-- Three-point signed rule at p_4 = 1 extracts the linear coefficient
from the restriction to an edge, annihilating constants and quadratics. -/
theorem extract (a b c : ℝ) :
    4 * (a + b/2 + c/4) - (a+b+c) - 3*a = b := by ring

/-- Subtracting the first-order correction removes all degree-five leakage. -/
theorem correction (u4 u5 f1 : ℝ) :
    f1*u4 + (u5 - f1*u4) = u5 := by ring

/-- Every row of normalized active incidences has mass in [0,1].
A common pool selected twice costs at most one per pool after summing sites. -/
theorem overlap {ι ρ : Type} [Fintype ι] [Fintype ρ] (w : ρ → ι → ℝ)
    (mass : ∀ r, 0 ≤ ∑ i, w r i ∧ ∑ i, w r i ≤ 1) :
    (∑ i, ∑ j, ∑ r, w r i * w r j) ≤ ∑ _r : ρ, (1 : ℝ) := by
  calc
    _ = ∑ i, ∑ r, ∑ j, w r i * w r j := by
      exact sum_congr rfl fun i _ => sum_comm
    _ = ∑ r, ∑ i, ∑ j, w r i * w r j := sum_comm
    _ ≤ _ := by
      refine sum_le_sum fun r _ => ?_
      simp only [← mul_sum, ← sum_mul]
      exact mul_le_one₀ (mass r).2 (mass r).1 (mass r).2

/-- Weighted sum of conditional squared norms controls an unnormalized mixture.
In particular this is the contraction used in the geometric tail bound. -/
theorem mixture (a b x y : ℝ) (ha : 0 < a) (hb : 0 < b) :
    (x+y)^2 / (a+b) ≤ x^2/a + y^2/b := by
  rw [div_le_iff₀ (add_pos ha hb)]
  have hx : x^2/a*a = x^2 := div_mul_cancel₀ _ ha.ne'
  have hy : y^2/b*b = y^2 := div_mul_cancel₀ _ hb.ne'
  have h : 2*x*y ≤ x^2/a*b + y^2/b*a := by
    apply le_of_mul_le_mul_left _ (mul_pos ha hb)
    nlinarith only [sq_nonneg (a*y-b*x),
      congrArg (fun z => z*b^2) hx, congrArg (fun z => z*a^2) hy]
  nlinarith

#print axioms extract
#print axioms correction
#print axioms overlap
#print axioms mixture
end DesignedLower
