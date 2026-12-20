import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReCap

/-- A unit Gram eigenvalue split at one. The lower side controls trace.
The upper side controls rank. -/
theorem tail (x : ℝ) (hx : 0 ≤ x) (h : x ≤ 1) :
    x ≤ 2 * (x/(1+x)) := by
  rw [← mul_div_assoc, le_div_iff₀ (by linarith : 0 < 1+x)]
  linarith [mul_le_mul_of_nonneg_left h hx]

theorem head (x : ℝ) (h : 1 ≤ x) : 1 ≤ 2 * (x/(1+x)) := by
  rw [← mul_div_assoc, le_div_iff₀ (by linarith : 0 < 1+x)]
  linarith

/-- The greedy union budget. At level k there are at most s^(k+1)
neighbors and each contributes at most 2 times s^(-5k), s at least 2. -/
theorem budget (s : ℝ) (hs : 2 ≤ s) (k : ℕ) (hk : 1 ≤ k) :
    s^(k+1)*(2/s^(5*k)) ≤ 2/(8:ℝ)^k := by
  have hs0 : 0 < s := by linarith
  have hk' : k+1 ≤ 2*k := by omega
  have h1 := pow_le_pow_right₀ (show 1 ≤ s by linarith) hk'
  have h2 : 8^k ≤ s^(3*k) := by
    rw [pow_mul]
    apply pow_le_pow_left₀ (by norm_num) _ k
    exact (show (8:ℝ) ≤ 2^3 by norm_num).trans
      (pow_le_pow_left₀ (by norm_num) hs 3)
  have h3 := mul_le_mul h1 h2 (by positivity) (by positivity)
  rw [← pow_add, show 2*k+3*k = 5*k by omega] at h3
  rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  linarith

#print axioms tail
#print axioms head
#print axioms budget
end ReCap
