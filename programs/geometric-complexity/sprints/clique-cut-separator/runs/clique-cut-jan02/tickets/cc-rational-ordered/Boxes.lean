import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderedBoxes
open Finset

/-- Twice the hit loss. -/
def J (x : ℝ) := (x - 1)*(x - 2)

/-- On the true literals, keep one of each. The ordered off-diagonal
    sum is twice the extra contribution from unordered pairs. -/
theorem copies {ι : Type*} (s : Finset ι) (c : ι → ℝ) :
    J (∑ i ∈ s, c i) =
    J s.card + ∑ i ∈ s, J (c i) +
    ∑ i ∈ s, ((∑ j ∈ s, (c i * c j - 1)) - (c i * c i - 1)) := by
  have step (i : ι) :
      J (c i) + ((∑ j ∈ s, (c i * c j - 1)) - (c i * c i - 1)) =
      c i * ((∑ j ∈ s, c j)-3) + (3 - s.card : ℝ) := by
    rw [sum_sub_distrib, ← mul_sum, sum_const, nsmul_eq_mul]
    unfold J
    ring
  rw [add_assoc, ← sum_add_distrib, sum_congr rfl (fun i _ => step i),
      sum_add_distrib, ← sum_mul, sum_const, nsmul_eq_mul]
  unfold J
  ring

/-- A pair-count coincidence requires dominance over every other variable. -/
theorem exception (c₂ c₃ c₄ outside other size : ℝ)
    (h₂ : 0 < c₂) (h₃ : 0 ≤ c₃) (h₄ : 0 < c₄) (h : 0 ≤ outside)
    (vanish : c₂ + outside * c₃ + (other - (size-1))*c₄ = 0) :
    other < size-1 := by
  by_contra! le
  linarith [mul_nonneg h h₃, mul_nonneg (sub_nonneg.mpr le) h₄.le]

/-- The size minus one is bounded by the product of the copy counts. -/
theorem pairCount (a b : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    a+b-1 ≤ a*b := by
  linarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

#print axioms copies
#print axioms exception
#print axioms pairCount
end OrderedBoxes
