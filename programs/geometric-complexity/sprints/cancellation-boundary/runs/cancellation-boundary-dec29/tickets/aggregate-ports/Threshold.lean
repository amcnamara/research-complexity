import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith

namespace RowThreshold

/-- The active deficit counts at least one per port differing from the bit. -/
theorem active (d a f x : ℤ) (hx : x = 0 ∨ x = 1)
    (hf : 0 ≤ f) (ht : f ≤ 3) (ha : 0 < a) (hc : a < 3*d) :
    f*(1-x) + (3-f)*x ≤ (3*d-a)*f - 3*x*(d*f-a) := by
  rcases hx with rfl | rfl
  · have h : 0 ≤ 3*d-a-1 := by omega
    linarith [mul_nonneg h hf]
  · have h : 0 ≤ a-1 := by omega
    linarith [mul_nonneg h (sub_nonneg.mpr ht)]

/-- Shear by the exact envelope value at one legal flag. Each additional
    flag needs an illegal row whose penalty absorbs its entire benefit. -/
theorem inactive (d a f x bad l : ℤ) (hd : 0 ≤ d) (ha : 0 ≤ a)
    (hx : x = 0 ∨ x = 1) (hf : 0 ≤ f)
    (hb : 0 ≤ bad) (h : f ≤ 1+bad)
    (hl : 0 ≤ l) (hs : d-a ≤ l) :
    x*(d*f-a) - l*f ≤ d*bad := by
  have hdb := mul_nonneg hd hb
  rcases hx with rfl | rfl
  · linarith [mul_nonneg hl hf]
  · by_cases h0 : f = 0
    · subst f
      linarith
    · have h1 : 0 ≤ f-1 := by omega
      linarith [mul_nonneg hl h1, mul_nonneg hd (sub_nonneg.mpr h)]

/-- At and outside either endpoint the scalar contributions all have one sign. -/
theorem endpoints (d a f : ℤ) (hd : 0 ≤ d) (hf : 0 ≤ f) (ht : f ≤ 3) :
    (a ≤ 0 → 0 ≤ d*f-a) ∧ (3*d ≤ a → d*f-a ≤ 0) := by
  constructor
  · intro h
    linarith [mul_nonneg hd hf]
  · intro h
    linarith [mul_nonneg hd (sub_nonneg.mpr ht)]

#print axioms active
#print axioms inactive
#print axioms endpoints
end RowThreshold
