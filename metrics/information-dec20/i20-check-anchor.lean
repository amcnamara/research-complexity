import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp

namespace AnchorCheck

/-- Reverse the corner conditioning. Here m is exterior mass, a and b
    are row probabilities of the two corners and e is exp(contrast). -/
theorem reverse {ι : Type} [Fintype ι] (m a b R e : ι → ℝ)
    (h : ∀ i, a i * R i = b i * e i)
    (pos : 0 < ∑ i, m i * b i) :
    (∑ i, m i * a i * R i) / (∑ i, m i * b i) =
    ∑ i, (m i * b i / (∑ j, m j * b j)) * e i := by
  rw [div_eq_iff pos.ne', Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [mul_assoc, h i, ← mul_assoc, mul_right_comm (_ / _) (e i), div_mul_cancel₀ _ pos.ne']

/-- Pointwise domination transfers an affinity bound for the entire
    proposal. The functions p and q are already square roots. -/
theorem dominate {ι : Type} [Fintype ι] (p b q : ι → ℝ) (c : ℝ)
    (hq : ∀ i, 0 ≤ q i) (hp : ∀ i, p i ≤ c*b i) :
    (∑ i, p i * q i) ≤ c * ∑ i, b i * q i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => by
    rw [← mul_assoc]
    exact mul_le_mul_of_nonneg_right (hp i) (hq i)

#print axioms reverse
#print axioms dominate
end AnchorCheck
