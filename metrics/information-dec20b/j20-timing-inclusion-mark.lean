import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MarkThreshold

/-- The same supporting inequality occurs at each posterior and
in the first change from inserting a rare new report channel. -/
theorem tangent (I C x L lam d h : ℝ) (scale : lam*h = C) :
    I-x*(C+L)+lam*(d+(x-1)*h) = I-C-x*L+lam*d := by
  linear_combination (x-1)*scale

/-- A perturbation of the mark weight moves along the original
curve. Taking the midpoint pays strictly less of both resources. -/
theorem both (u v lam : ℝ) (pos : 0 < lam) (h : u + lam*v < 0) :
    ∃ w : ℝ, u-lam*w < 0 ∧ v+w < 0 := by
  refine ⟨(u/lam-v)/2, ?_, ?_⟩
  · have he : lam*(u/lam) = u := by
      rw [mul_div_cancel₀ _ pos.ne']
    nlinarith
  · have hh : u/lam < -v := (div_lt_iff₀ pos).mpr (by nlinarith)
    linarith

/-- The next weighted coefficient extends the previous one by
a nonnegative increment relative to the denominator weights. -/
theorem append (x u v r : ℝ) (hu : 0 < u) (hv : 0 < v)
    (h : r ≤ u*x) :
    r/u ≤ (r+v*x)/(u+v) := by
  rw [div_le_div_iff₀ hu (by linarith : 0 < u+v)]
  nlinarith [mul_le_mul_of_nonneg_right h hv.le]

/-- Pairwise symmetrization after changing the positive series weights. -/
theorem pair (a b x y : ℝ) (hab : a ≤ b) (hxy : x ≤ y) :
    a*y+b*x ≤ a*x+b*y := by
  nlinarith

#print axioms tangent
#print axioms both
#print axioms append
#print axioms pair
end MarkThreshold
