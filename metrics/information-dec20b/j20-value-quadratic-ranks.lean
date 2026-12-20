import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ShiftProfile

/-- After translating by a nearest member, the sum of two translated
ranks bounds the unshifted rank of their difference. -/
theorem phase (r u w : ℕ) (hr : r ≤ u) (hw : w ≤ r+u) :
    r+w ≤ 4*u := by omega

/-- Restrict only once after summation. -/
theorem cost (n k t r d : ℕ)
    (h : 16*(t*r) ≤ n*k) (hd : 32*d ≤ n*k) :
    4*(2*(t*r)+2*d) < n*k ∨ n*k=0 := by omega

/-- The dimensions required for the tuple map exceed the budget. -/
theorem scale (B t r n k e : ℝ) (he : 0 < e)
    (htr : n*k ≤ 32*(t*r)) (hb : 64*B ≤ e*(n*k))
    : B < t*(e*r/2) ∨ B = t*(e*r/2) := by
  have h := mul_le_mul_of_nonneg_left htr he.le
  apply lt_or_eq_of_le
  nlinarith

#print axioms phase
#print axioms cost
#print axioms scale
end ShiftProfile
