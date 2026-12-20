import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValuePayoff

/-- Two directional product bounds plus contraction control the
coupling needed to restore the clipped observation law. -/
theorem restore (a b t e u : ℝ)
    (h₁ : a ≤ t + b/3) (h₂ : b ≤ e + a/3)
    (hc : u ≤ a + b) : u ≤ 3/2 * (t + e) := by
  linarith

/-- The positive score improvement is inconsistent with the two
relative entropy bounds. xt and xe denote the two square roots.
hb is the scalar entropy bound on the small-edit interval. -/
theorem contradiction (d R t e xt xe a b u H gain : ℝ)
    (hr : d - 1/4294967296 ≤ R)
    (ht : t ≤ 1/18446744073709551616)
    (st : xt*xt = t) (se : xe*xe = e)
    (he : e = d - R + 2*t + xt)
    (h₁ : a ≤ xt + b/3) (h₂ : b ≤ xe + a/3)
    (hu : u ≤ a + b)
    (hb : u ≤ 1/16384 → H ≤ 16/16384)
    (hg : 1/144 < gain)
    (hedit : R-t ≤ t+H+5*u+d-gain+xt+u) : False := by
  have hxt : xt ≤ 1/4294967296 := by
    nlinarith only [ht, st, sq_nonneg (xt - 1/4294967296)]
  have hei : e ≤ 1/1073741824 := by linarith only [ht, hxt, he, hr]
  have hxe : xe ≤ 1/32768 := by
    nlinarith only [hei, se, sq_nonneg (xe - 1/32768)]
  have small : u ≤ 1/16384 := by
    linarith only [hxt, hxe, restore a b xt xe u h₁ h₂ hu]
  linarith only [small, ht, hr, hxt, hb small, hg, hedit]

#print axioms restore
#print axioms contradiction
end ValuePayoff
