import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace PairedProbes

/-- Average two tied-word evaluations at opposite perturbations. -/
theorem paired (a b y v w d e : ℝ) (he : e ≠ 0)
    (hb : b*b = b) :
    ((a-b)*(w+e*d)*((1+y*v)/2-b) +
     (a-b)*(w-e*d)*((1-y*v)/2-b))/e =
    (a + b - 2*a*b)*w/e + (a-b)*d*y*v := by
  have h : (a-b)*(w+e*d)*((1+y*v)/2-b) +
      (a-b)*(w-e*d)*((1-y*v)/2-b) =
      (a + b - 2*a*b)*w + ((a-b)*d*y*v)*e := by
    linear_combination 2*w*hb
  rw [h, add_div, mul_div_cancel_right₀ _ he]

/-- The price correction is the sum of two nonnegative products per orientation. -/
theorem residual (L R r c : ℝ) (hL : 0 ≤ L) (hr : r ≤ R) (hc : c ≤ L*r) :
    L*R-c = L*(R-r)+(L*r-c) ∧ 0 ≤ L*(R-r) ∧ 0 ≤ L*r-c := by
  exact ⟨by ring, mul_nonneg hL (sub_nonneg.mpr hr), sub_nonneg.mpr hc⟩

/-- Cancelling the two opposite first variations leaves the same intercept. -/
theorem centers (a b x y t e : ℝ) :
    t*((a+x)-(b+y))/e + t*((a-x)-(b-y))/e = (2*t/e)*(a-b) := by
  ring

#print axioms paired
#print axioms residual
#print axioms centers
end PairedProbes
