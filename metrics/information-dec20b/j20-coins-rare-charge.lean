import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RareCharge

/-- The complement contribution to a Bernoulli entropy, in nats. -/
theorem correction (p : ℝ) (hp : p < 1) :
    -(1-p) * Real.log (1-p) ≤ p := by
  have h : 0 < 1-p := sub_pos.mpr hp
  have hlog := Real.log_le_sub_one_of_pos (inv_pos.mpr h)
  rw [Real.log_inv] at hlog
  calc
    _ = (1-p)*(-Real.log (1-p)) := by ring
    _ ≤ (1-p)*((1-p)⁻¹-1) := mul_le_mul_of_nonneg_left hlog h.le
    _ = p := by rw [mul_sub, mul_inv_cancel₀ h.ne', mul_one]; ring

/-- The scaled bulk contribution when k is one less than power order. -/
theorem bulk (N t x β : ℝ) (k : ℕ) (mass : N*x = t*β) :
    N*x^(k+1) = t*β*x^k := by
  rw [pow_succ, ← mass]
  ring

/-- Transfer (4) to equality of normalized powers. -/
theorem matched (a b x y β w : ℝ) (k : ℕ) (h : w ≠ 0)
    (eq : b = a + β/w*(x^k-y^k)) :
    w*a + β*x^k = w*b + β*y^k := by
  rw [eq, mul_add, ← mul_assoc w (β/w), mul_div_cancel₀ _ h]
  ring

/-- The midpoint radius is attained uniformly without observations. -/
theorem midpoint (s L C : ℝ) (lo : L/2 ≤ s) (hi : s ≤ L+C) :
    |s - (3*L/4+C/2)| ≤ L/4+C/2 := by
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms correction
#print axioms bulk
#print axioms matched
#print axioms midpoint
end RareCharge
