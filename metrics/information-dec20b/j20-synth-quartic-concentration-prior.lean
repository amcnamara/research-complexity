import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace QuarticComparison

-- A tilt with values a and b and original plus probability p.
theorem tilt (p a b : ℝ) (hz : 0 < p*a + (1-p)*b) :
    (p*a / (p*a + (1-p)*b) - p) * (p*a + (1-p)*b) =
      p*(1-p)*(a-b) := by
  field_simp
  ring

theorem conditional (p u : ℝ) (hu : 0 ≤ u) :
    2*p*(1-p)*u ≤ u/2 := by
  nlinarith [mul_nonneg (sq_nonneg (p-1/2)) hu]

-- Gaussian variance contribution when one edge participates at most four times.
theorem multiplicity (x k : ℝ) (hl : -k ≤ x) (hr : x ≤ k) (hk : k ≤ 4) :
    x^2 ≤ 4*k := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hr) (show 0 ≤ k+x by linarith)]

#print axioms tilt
#print axioms conditional
#print axioms multiplicity
end QuarticComparison
