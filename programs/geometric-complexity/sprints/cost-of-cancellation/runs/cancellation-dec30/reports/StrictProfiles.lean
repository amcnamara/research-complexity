import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StrictProfiles

/-- Eliminating the raw pivot keeps the new gap fixed. -/
theorem eliminate (a r b t : ℝ) :
    (a - t * b) + (r + t * b) = a + r := by ring

/-- Subtract the value at the base of the inverse ray. -/
theorem response (base A dot Z t : ℝ) (ht : 0 < t)
    (ray : base + t*A = base + t*dot + t*Z) : Z = A-dot := by
  apply mul_left_cancel₀ ht.ne'
  linarith

def hinge (x : ℝ) := max x 0

/-- Shift the centre by one unit in either direction to isolate one kink. -/
theorem atKink : hinge (0+1) + hinge (0-1) - 2 * hinge 0 = 1 := by
  unfold hinge
  rw [max_eq_left (by linarith : (0:ℝ) ≤ 0+1),
    max_eq_right (by linarith : (0:ℝ)-1 ≤ 0), max_self]
  ring

theorem offKink (x : ℝ) (sep : x ≤ -1 ∨ 1 ≤ x) :
    hinge (x+1) + hinge (x-1) - 2 * hinge x = 0 := by
  unfold hinge
  rcases sep with h|h
  · rw [max_eq_right (by linarith : x+1 ≤ 0), max_eq_right (by linarith : x-1 ≤ 0),
      max_eq_right (by linarith : x ≤ 0)]
    ring
  · rw [max_eq_left (by linarith : 0 ≤ x+1), max_eq_left (by linarith : 0 ≤ x-1),
      max_eq_left (by linarith : 0 ≤ x)]
    ring

/-- On one leaf, including or dropping a strict entry triples the subset weight. -/
theorem subsetStep (k : ℕ) : 3^k + 2 * 3^k = (3:ℕ)^(k+1) := by
  rw [pow_succ]
  ring

/-- Cancellation in the weighted incidence count on all open orthants. -/
theorem profiles (s j records incidences : ℕ)
    (low : 2^s * records ≤ incidences) (high : incidences ≤ 2^s * 2^j * 3^j) :
    records ≤ 6^j := by
  have h := low.trans high
  rw [mul_assoc, ← mul_pow] at h
  exact Nat.le_of_mul_le_mul_left h (pow_pos (by decide) _)

end StrictProfiles
