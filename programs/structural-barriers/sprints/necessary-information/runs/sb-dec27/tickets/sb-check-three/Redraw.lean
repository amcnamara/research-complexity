import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Loss from redrawing a uniform member of a fiber, even when the
legal words do not form a product. -/
namespace Redraw

variable {X Y : Type*} [Fintype X] [Fintype Y] [DecidableEq Y]

/-- With X uniform, the chance of keeping the original word after erasing
a coordinate and redrawing conditionally, multiplied by the size of X.
An empty fiber contributes zero. -/
theorem stay (erase : X → Y) :
    (∑ x : X, (Fintype.card {a : X // erase a = erase x} : ℚ)⁻¹) ≤
      (Fintype.card Y : ℚ) := by
  let prob (y : Y) := (Fintype.card {a : X // erase a = y} : ℚ)⁻¹
  change (∑ x : X, prob (erase x)) ≤ _
  rw [← Fintype.sum_fiberwise' erase prob]
  calc
    _ ≤ ∑ _y : Y, (1 : ℚ) := by
      refine Finset.sum_le_sum fun y _ => ?_
      rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
      dsimp only [prob]
      by_cases hz : (Fintype.card {a : X // erase a = y} : ℚ) = 0
      · rw [hz, zero_mul]
        norm_num
      · exact (mul_inv_cancel₀ hz).le
    _ = _ := by simp

/-- The new erasure may coincide with the old one. -/
theorem overlap (p q : ℚ) (hp : p ≤ 1/128) (hq : q ≤ 1/128) :
    p + (1-p)*q ≤ 1/128 + (127/128)*(1/128) := by
  have h := mul_le_mul_of_nonneg_right hp (show 0 ≤ 1-q by linarith)
  linarith

#print axioms stay
#print axioms overlap
end Redraw
