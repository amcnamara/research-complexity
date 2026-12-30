import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TraceDirections
open Finset

/-- A pivot reading on adjacent lengths, with all other terms fixed. -/
theorem pivot (b x low high : ℝ) (hl : low = b) (hh : high = b + 1)
    (hx : x = 0 ∨ x = 1) :
    (1 - x) * low + x * high = b + x := by
  rcases hx with h | h <;> rw [hl, hh, h] <;> ring

/-- The sign of a single height coefficient suffices for the choice of lift. -/
theorem selectHeight (c lo hi t : ℝ) (hl : lo ≤ t) (hh : t ≤ hi) :
    c * t ≤ c * (if 0 ≤ c then hi else lo) := by
  split
  · exact mul_le_mul_of_nonneg_left hh (by assumption)
  · exact mul_le_mul_of_nonpos_left hl (le_of_not_ge (by assumption))

/-- Removing the pivot offsets restores the same binary score. -/
theorem adjust (base offset h : ℝ) :
    base + offset * h + (-offset - 1) * h = base - h := by ring

/-- Both perturbed rows vanish on a column tight at their midpoint. -/
theorem sides (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hab : a + b = 0) :
    a = 0 ∧ b = 0 := by constructor <;> linarith

/-- Tightness removes every positive row factor at a used slot. -/
theorem tight {ι : Type*} (s : Finset ι) (a z : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hz : ∀ i ∈ s, 0 ≤ z i)
    (h : (∑ i ∈ s, a i * z i) = 0) (i : ι) (hi : i ∈ s) (hp : 0 < z i) :
    a i = 0 := by
  have h0 := (sum_eq_zero_iff_of_nonneg (fun j hj => mul_nonneg (ha j hj) (hz j hj))).mp h i hi
  exact (mul_eq_zero.mp h0).resolve_right (ne_of_gt hp)

/-- The centered change of two loss rows is the projected direction. -/
theorem center (h₁ h₂ px py dx dy e : ℝ) :
    ((h₁ - (px + e * dx)) - (h₂ - (px - e * dx))) -
    ((h₁ - (py + e * dy)) - (h₂ - (py - e * dy))) =
    -2 * e * (dx - dy) := by ring

/-- The two opposite gap rows cannot both be paid at a fixed sign. -/
theorem oneSlot (x y m : ℝ) (hm : m = max x y) :
    m - x = 0 ∨ m - y = 0 := by
  rcases le_total x y with h | h
  · right; rw [hm, max_eq_right h, sub_self]
  · left; rw [hm, max_eq_left h, sub_self]

#print axioms pivot
#print axioms selectHeight
#print axioms adjust
#print axioms sides
#print axioms tight
#print axioms center
#print axioms oneSlot
end TraceDirections
