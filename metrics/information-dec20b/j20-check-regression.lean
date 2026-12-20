import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PosteriorCheck

/-- Orthogonal coordinate test on the current space after projection
along the incoming normalized column, whose mean is one. -/
theorem projection (d b g p z e : ℝ) (he : e = d*p-z) :
    b*g-z = d*(g-p) + (e-g*(d-b)) := by
  rw [he]
  ring

/-- The defect is a single conditional mean after subtracting the
ridge-predicted scalar and its unconditional mean. -/
theorem centered (h h0 f f0 a : ℝ) :
    h-h0-(f-f0)*a = (h-f*a)-(h0-f0*a) := by ring

/-- An entire terminal cylinder can cost at most its true mass in
the one-sided deficit, paid for by its excess under this stop. -/
theorem cylinder (p q loss : ℝ) (stop : 2*p ≤ q) (maxLoss : loss ≤ p) :
    loss ≤ |q-p| := by
  exact le_trans (by linarith : loss ≤ q-p) (le_abs_self _)

/-- Taking a sign at an estimated coordinate still certifies an
absolute residual. In particular the convention at zero is immaterial. -/
theorem estimate (a b h : ℝ) (sh : h*b = |b|) (hh : |h| ≤ 1) :
    |a| ≤ h*a + 2*|a-b| := by
  have h1 : |a| ≤ |a-b| + |b| := by
    simpa using abs_add_le (a-b) b
  have h2 : -(h*(a-b)) ≤ |a-b| := by
    apply le_trans (neg_le_abs _)
    rw [abs_mul]
    exact mul_le_of_le_one_left (abs_nonneg _) hh
  linarith

#print axioms projection
#print axioms centered
#print axioms cylinder
#print axioms estimate
end PosteriorCheck
