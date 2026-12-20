import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

open Finset
namespace SideCheck

/-- Every input row keeps exactly mass b while staying under both laws. -/
theorem equalKeep {I : Type*} [Fintype I] (p q : I → ℝ) (b a : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i)
    (ha : ∑ i, min (p i) (q i) = a) (hb : 0 < b) (le : b ≤ a) :
    (∑ i, b / a * min (p i) (q i)) = b ∧
    ∀ i, 0 ≤ b / a * min (p i) (q i) ∧
      b / a * min (p i) (q i) ≤ min (p i) (q i) := by
  have pos := hb.trans_le le
  constructor
  · rw [← mul_sum, ha, div_mul_cancel₀ _ pos.ne']
  · intro i
    have lo := le_min (hp i) (hq i)
    exact ⟨mul_nonneg (div_nonneg hb.le pos.le) lo,
      mul_le_of_le_one_left lo ((div_le_one pos).mpr le)⟩

#print axioms equalKeep
end SideCheck
