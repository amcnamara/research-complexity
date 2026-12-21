import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PoolBudget
/-- Cancellation of the two transient terms at the two nodes. -/
theorem transient (a b : ℝ) : 4 * (4 * (a-b)) + 16 * (b-a) = 0 := by ring

/-- Diagonal and distinct draws from a centered population. -/
theorem variance (n k v c : ℝ) (hc : (n-1)*c = -v) :
    (n-1)*(k*v+k*(k-1)*c) = k*(n-k)*v := by
  have h := congrArg (fun z : ℝ => k*(k-1)*z) hc
  dsimp at h
  linarith

/-- Uniform cost after charging a subset of arbitrary size. -/
theorem charge (t k n : ℝ) (hk : k ≤ n) (hp : 0 ≤ k) :
    k*t^2 + (k*t/n)^2 ≤ k*t^2 + k*t^2/n := by
  by_cases h : n = 0
  · simp [h]
  have hn : 0 < n^2 := sq_pos_of_ne_zero h
  apply (mul_le_mul_right hn).mp
  have e : (k*t/n)^2 * n^2 = k^2*t^2 := by
    rw [div_pow, div_mul_cancel₀ _ hn.ne', mul_pow]
  have e' : k*t^2/n * n^2 = k*t^2*n := by
    rw [sq n, ← mul_assoc, div_mul_cancel₀ _ h]
  rw [add_mul,add_mul,e,e']
  nlinarith [mul_nonneg (sub_nonneg.mpr hk) (mul_nonneg hp (sq_nonneg t))]
end PoolBudget
