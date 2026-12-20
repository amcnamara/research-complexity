import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace AnonymousPrice

noncomputable def term (a : ℝ) := a^3 - 4/3*a^2

/-- For a fixed pair sum, the cubic contrast is affine in the pair product. -/
theorem pair (a b : ℝ) :
    term a + term b - term (a+b) = a*b*(8/3-3*(a+b)) := by
  unfold term
  ring

/-- If an extremum has unequal positive parts, one can delete one of them.
The two comparisons use the endpoint and the equal split. -/
theorem flatten (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hne : a ≠ b)
    (hz : 0 ≤ a*b*c) (he : ((a+b)/2)^2*c ≤ a*b*c) : c = 0 := by
  have hp : 0 < a*b := mul_pos ha hb
  have hnn : 0 ≤ c := by
    apply le_of_mul_le_mul_left _ hp
    simpa using hz
  have hd : 0 < (a-b)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
  apply le_antisymm _ hnn
  apply le_of_mul_le_mul_left _ hd
  nlinarith

/-- Contrast for one row expressed in the sums of marginal cumulants. -/
theorem identify (s t : ℝ) :
    48/7*(t - 4/3*s + 5/12) =
      48/7*((1-3*s+2*t)/2 - (1-s)/6 + 1/12) := by ring

/-- The four-distinct-letter fourth cumulant of one categorical draw.
The centered fourth moment is minus three times the product. -/
theorem fourth (a b c d : ℝ) (hs : a+b+c+d = 1) :
    -(1-a)*b*c*d*a - a*(1-b)*c*d*b - a*b*(1-c)*d*c - a*b*c*(1-d)*d
      - ((-a*b)*(-c*d) + (-a*c)*(-b*d) + (-a*d)*(-b*c)) = -6*a*b*c*d := by
  linear_combination a*b*c*d*hs

/-- Squared root difference is bounded by the squared mass difference
divided by the first mass. Here x,y denote square roots. -/
theorem central (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (x-y)^2*x^2 ≤ (x^2-y^2)^2 := by
  have h : x^2 ≤ (x+y)^2 := by nlinarith [mul_nonneg hx hy]
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg (x-y))]

#print axioms pair
#print axioms flatten
#print axioms identify
#print axioms fourth
#print axioms central
end AnonymousPrice
