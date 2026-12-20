import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace FrequencyBit

/-- Twice the empirical short frequency is t, and u is the
fractional imbalance in the two group sizes. -/
theorem split (a g t u : ℝ)
    (ha : 0 ≤ a) (hg : 0 ≤ g) (hg1 : g ≤ 1)
    (hu : 0 ≤ u) (hu1 : u ≤ 1/65536)
    (ht : t = (1-u)*a + (1+u)*g) :
    (t ≤ 7/9 → (9/14)*g ≤ 1/2 + 65536*a) ∧
    (7/9 < t → 1/2 + 65536*a < g → 7/9 - 2/65536 ≤ g) := by
  have hlo : g ≤ t := by
    nlinarith [mul_nonneg hu hg, mul_nonneg (show 0 ≤ 1-u by linarith) ha]
  have hhi : t ≤ a + g + 1/65536 := by
    nlinarith [mul_nonneg hu ha, mul_le_mul_of_nonneg_left hg1 hu]
  constructor
  · intro h
    linarith
  · intro h need
    linarith

/-- Check exactly the layers that may be needed, keeping the small
requested short fraction even on a high-frequency word. -/
theorem layer (a g v : ℝ)
    (ha : 0 ≤ a) (hg : 0 ≤ g) (hg1 : g ≤ 1)
    (hv : v ≤ 1) (hn : 1/2 + 65536*a < g*v) :
    a ≤ 1/65536 ∧ 1/2 < g*v ∧ 1/2 + 65536*a < g := by
  have hgv := mul_le_mul_of_nonneg_left hv hg
  constructor
  · linarith
  constructor <;> linarith

theorem separation (l h d : ℝ) (low : l < 148/1000)
    (high : h < 148/1000) (no_header : 152/1000 < d) :
    max l h < 3/20 ∧ 3/20 < d := by
  rw [max_lt_iff]
  constructor
  · constructor <;> linarith
  · linarith

#print axioms split
#print axioms layer
#print axioms separation
end FrequencyBit
