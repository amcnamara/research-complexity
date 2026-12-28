import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Quarter

-- The row margin for a variable input correlation r.
theorem margin (L a r p : ℚ) (hl : 1 ≤ L) (ha : 0 ≤ a)
    (lo : 0 ≤ r) (hi : r ≤ 1/2)
    (noise : L*a + r*(1-a)^2 ≤ L*(1-2*p)) :
    r ≤ L*(1-2*p) := by
  have base : 0 ≤ L-2*r := by linarith
  linarith [mul_nonneg base ha, mul_nonneg lo (sq_nonneg a)]

-- Upper bound on the base of the read-degree probability estimate.
theorem mgf (L r p : ℚ) (lo : 0 ≤ r) (m : r ≤ L*(1-2*p)) :
    4*p*(1-p)*L^2 ≤ L^2-r^2 := by
  have k : 0 ≤ L*(1-2*p)+r := by linarith
  linarith [mul_nonneg (sub_nonneg.mpr m) k]

-- Two possible truths on one transcript force a loss on at least one side.
theorem ambiguity (e₁ e₂ r : ℚ) (triangle : (1-r)/2 ≤ e₁ + e₂) :
    (1-r)/4 ≤ e₁ ∨ (1-r)/4 ≤ e₂ := by
  by_cases h : (1-r)/4 ≤ e₁
  · exact Or.inl h
  · right
    linarith

-- When all reply bits are repeated eight times, exactly h rows differ.
theorem midpoint (N h : ℕ) (cut : 2*h < N) : 4*(4*h) < 8*N := by omega

#print axioms margin
#print axioms mgf
#print axioms ambiguity
#print axioms midpoint
end Quarter
