import Mathlib.Data.Nat.Basic

namespace QuotientEdges

/-- Replacing two large classes by their union buys one full window. -/
theorem gain (a b w : ℕ) (ha : w ≤ a) (hb : w ≤ b) :
    a + b - w = a - w + (b - w) + w := by omega

theorem smallGain (a b w : ℕ) (ha : w ≤ a) (hb : b < w) :
    a + b - w = a - w + (b - w) + b := by omega

/-- Separation in a bin for any two large components. -/
theorem detect (base merged lo w : ℕ)
    (h : lo ≤ base) (hu : base < lo + w)
    (cases : merged = base ∨ merged = base + w) :
    lo + w ≤ merged ↔ merged ≠ base := by omega

/-- Pairs outside the tested component are paid only in the common sum. -/
theorem guard (total outCount allHere unresolved lo w allowance : ℕ)
    (h : lo ≤ total) (hu : total < lo + w)
    (count : allHere + outCount = total + unresolved) :
    (unresolved ≤ allowance → allHere + outCount < lo + allowance + w) ∧
    (allHere + outCount < lo + allowance + w → unresolved < allowance + w) := by
  omega

/-- Losing all roots from one large class is enough. -/
theorem compare (g h lo w : ℕ) (lower : lo ≤ g) (upper : g < lo + w) :
    (g = h → lo ≤ h) ∧ (h + w ≤ g → ¬ lo ≤ h) := by omega

#print axioms gain
#print axioms smallGain
#print axioms detect
#print axioms guard
#print axioms compare
end QuotientEdges
