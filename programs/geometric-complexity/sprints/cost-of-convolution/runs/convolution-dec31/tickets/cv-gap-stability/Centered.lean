import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace GapCentered

/-- Selector penalty for all selectors strictly beats any smaller
    selector set at the bottom if the mixed part can only decrease. -/
theorem allSelectors {t u p a b : ℝ} (ht : 3 ≤ t) (hu : 0 ≤ u) (hlt : u < t)
    (hp : 0 < p) (mixed : a ≤ b) :
    p - p * (t - 1)^2 + a < p - p * (u - 1)^2 + b := by
  have d : 0 < (t - u) * (t + u - 2) :=
    mul_pos (by linarith) (by linarith)
  have h : (u - 1)^2 < (t - 1)^2 := by linarith only [d]
  linarith only [mixed, mul_lt_mul_of_pos_left h hp]

/-- With two rows fixed at -m, one more payload always lowers the
    score at the full selector set, even with zero other mixed prices. -/
theorem allPayload {k m x y : ℝ} (hk : k + 1 ≤ m) (step : y ≤ x - 2*m) :
    (k + 1)^2 + y < k^2 + x := by
  linarith

/-- The only two defect tests used in (19). T is the value of the
    common sum, p and q the errors on the two comparison vectors. -/
theorem centered {x v p q T B C : ℝ} (left : |x + q - T| ≤ B)
    (right : |v + p - T| ≤ B) (plus : |p| ≤ C) (minus : |q| ≤ C) :
    |x - v| ≤ 2*B + 2*C := by
  rw [abs_le] at left right plus minus ⊢
  constructor <;> linarith

/-- Cancel a common constant on a cell, allowing either a nonnegative
    reflected Jensen contribution or an affine reflected support. -/
theorem average {I : Type*} (s : Finset I) (w E : I → ℝ)
    {base c δ a b h r q : ℝ} (weight : ∀ i ∈ s, 0 ≤ w i)
    (unit : ∑ i ∈ s, w i = 1)
    (atBase : |base - c| ≤ δ) (atCell : ∀ i ∈ s, |E i - c| ≤ δ)
    (cell : a*h + b*r = -q - ((∑ i ∈ s, w i * E i) - base))
    (neg : 0 ≤ q) (reflection : 0 ≤ b*r) :
    a*h ≤ 2*δ := by
  have lower : ∑ i ∈ s, w i * (c - δ) ≤ ∑ i ∈ s, w i * E i := by
    refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left ?_ (weight i hi)
    linarith only [(abs_le.mp (atCell i hi)).1]
  rw [← Finset.sum_mul, unit, one_mul] at lower
  linarith only [lower, (abs_le.mp atBase).2, cell, neg, reflection]

#print axioms allSelectors
#print axioms allPayload
#print axioms centered
#print axioms average

end GapCentered
