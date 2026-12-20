import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CriticalSeed

theorem paid (a s d t : ℝ) (ha : d*t ≤ a) (hs : (d+2)*t ≤ a+s) :
    0 ≤ max 0 (2*t-s) ∧ d*t ≤ a-max 0 (2*t-s) ∧ 2*t ≤ s+max 0 (2*t-s) := by
  constructor
  · exact le_max_left _ _
  constructor
  · have h : max 0 (2*t-s) ≤ a-d*t := max_le (by linarith) (by linarith)
    linarith
  · linarith [le_max_right 0 (2*t-s)]

theorem overload (x m : ℝ) :
    4*(1-m)*max 0 (x-1) ≤ (x-m)^2 := by
  rcases le_total (x-1) 0 with h|h
  · rw [max_eq_left h, mul_zero]
    exact sq_nonneg _
  · rw [max_eq_right h]
    nlinarith [sq_nonneg (x+m-2)]

/-- Contradiction from a retained high-erasure tail: the sum-rate
offset is (d+2)*t and the tail lies at least eta above t. -/
theorem tail {t eta d shift err : ℝ} (h : 0 < d+2)
    (small : err < (d+2)*eta) (hs : shift ≤ -(t+eta))
    (bound : -((d+2)*t) ≤ (d+2)*shift + err) : False := by
  nlinarith [mul_le_mul_of_nonneg_left hs h.le]

#print axioms paid
#print axioms overload
#print axioms tail
end CriticalSeed
