import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- One fixed extra threshold distinguishes either promise on a close pair. -/
namespace GroupSlots

theorem margin (p q : ℝ) (close : |p-q| ≤ 1/12) :
    (p ≤ 1/3 → q ≤ 5/12) ∧ (2/3 ≤ p → 7/12 ≤ q) := by
  obtain ⟨lower, upper⟩ := abs_le.mp close
  constructor <;> intro h <;> linarith

theorem variance (v failure : ℝ) (bound : v ≤ 1/(4*288))
    (loss : failure * (1/12)^2 ≤ v) : failure ≤ 1/8 := by
  linarith

theorem affine (m : ℕ) (large : 287 ≤ m) :
    2*m + 288 - 1 = 2*m+287 ∧ 2*m+287 ≤ 3*m := by
  omega

theorem shift (m n : ℕ) (same : 2*m+287 = 2*n+287) : m = n := by
  omega

theorem common (p q : ℝ) (close : |p-q| ≤ 1/12) (signal : ℝ)
    (low : q ≤ 5/12 → signal ≤ 1/8)
    (high : 7/12 ≤ q → 7/8 ≤ signal) :
    (p ≤ 1/3 → signal ≤ 1/3) ∧ (2/3 ≤ p → 2/3 ≤ signal) := by
  obtain ⟨s, t⟩ := margin p q close
  constructor
  · intro h
    linarith [low (s h)]
  · intro h
    linarith [high (t h)]

#print axioms margin
#print axioms variance
#print axioms affine
#print axioms shift
#print axioms common
end GroupSlots
