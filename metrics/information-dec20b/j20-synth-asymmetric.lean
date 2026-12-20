import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Asymmetric

/-- Cancellation on each of the interior rows. -/
theorem cancel (N k c d : ℝ) (hN : 0 < N) (h : (N-k)*c=(k+1)*d) :
    (1-k/N)*c - ((k+1)/N)*d = 0 := by
  field_simp
  linarith

theorem ratio (n N k : ℝ) :
    (N-k)*(2*n-N) - (n-k)*N = (N-n)*(2*k-N) := by ring

theorem signed_site (p b z : ℝ) :
    (1-p) - p*(b-(1-b)*z) =
    (1-p)+p*(1-2*b)+p*(1-b)*(z-1) := by ring

/-- Integrand for a further isolated slot. -/
theorem diff (u : ℝ) (s j : ℕ) :
    u^j*(1-u)^s - u^(j+1)*(1-u)^s = u^j*(1-u)^(s+1) := by ring

theorem block (k : ℕ) (hk : 2 ≤ k) : k ≤ 2*(k-1) := by omega

theorem expose (p u c : ℝ) (hu : 1 ≤ u) (hp : p ≤ c) (hc : 0 ≤ c) :
    1-p + p*u ≤ 1+c*u := by
  linarith [mul_le_mul_of_nonneg_right hp (sub_nonneg.mpr hu)]

#print axioms cancel
#print axioms ratio
#print axioms signed_site
#print axioms diff
#print axioms block
#print axioms expose
end Asymmetric
