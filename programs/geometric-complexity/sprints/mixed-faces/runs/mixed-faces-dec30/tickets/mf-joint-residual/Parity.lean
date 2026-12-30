import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ResidualParity

/-- Two almost saturated rectangles cannot have the minimal overlap. -/
theorem disjoint (a b volume overlap : ℝ)
    (ha : a ≤ volume/256) (hb : b ≤ volume/256)
    (budget : overlap ≤ a+b) (gap : 0 < overlap → volume/64 ≤ overlap) :
    overlap ≤ 0 := by
  by_contra! ho
  linarith [gap ho]

/-- The first label fixes the left bank. If it pays on both left bits,
the other label leaves a second position whenever one position is paid. -/
def selected (otherLeft otherRight : Bool → Bool) (side a b : Bool) :=
  if side then otherLeft a else otherRight b

theorem second (otherLeft otherRight : Bool → Bool) (side a b : Bool)
    (first : selected otherLeft otherRight side a b = true) :
    (selected otherLeft otherRight side (!a) b = true ∨
     selected otherLeft otherRight side a (!b) = true) := by
  cases side
  · exact Or.inl first
  · exact Or.inr first

/-- Numeric slack in the per-label norm bound. -/
theorem reserve (t literal exceptional : ℝ)
    (ht : t * t = 2)
    (hl : 16 * literal ≤ 1)
    (he : 16 * exceptional ≤ 1) :
    (2+t)/4 + literal + exceptional < 1 := by
  nlinarith [sq_nonneg (t - 3/2)]

theorem exactList (t r : ℝ) (ht : t*t = 2) (hr : 48*(r*r) ≤ 1) :
    (2+t)/4 + r < 1 := by
  have ht' : t < 99/70 := by nlinarith [sq_nonneg (t - 99/70)]
  have hr' : r < 29/200 := by nlinarith [sq_nonneg (r - 29/200)]
  linarith

theorem paired (P O D q : ℝ) (sum : P + O = D) :
    (P-O)/2 + (1/2-q)*D = P-q*D := by
  linarith

#print axioms disjoint
#print axioms second
#print axioms reserve
#print axioms exactList
#print axioms paired
end ResidualParity
