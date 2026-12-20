import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Drift

/-- Lower bound for a pair of conditional sign variances. -/
theorem pair (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    1-a-b ≤ (1-a)*(1-b) := by nlinarith

/-- Integrated variance crosses zero in the admissible tilt range. -/
theorem bracket (m μ left right : ℝ) (hm : 0 < m)
    (lo : -(m/63) ≤ μ) (hi : μ ≤ m/63)
    (hl : m/32 ≤ left-μ) (hr : m/32 ≤ μ-right) :
    0 < left ∧ right < 0 := by constructor <;> linarith

/-- A unit additive error on the normalized drift suffices when
    the baseline scale is at least one. -/
theorem estimate (a b w cap : ℝ) (hw : 1 ≤ w) (hc : 0 ≤ cap)
    (err : b ≤ a+1) : min cap (max w b) ≤ 2 * min cap (max w a) := by
  have h₁ : min cap (max w b) ≤ 2 * cap := by
    linarith [min_le_left cap (max w b)]
  have h₂ : min cap (max w b) ≤ 2 * max w a := by
    apply le_trans (min_le_right _ _)
    apply max_le
    · linarith [le_max_left w a]
    · linarith [le_max_left w a, le_max_right w a]
  rcases le_total cap (max w a) with h|h
  · rwa [min_eq_left h]
  · rwa [min_eq_right h]

#print axioms pair
#print axioms bracket
#print axioms estimate
end Drift
