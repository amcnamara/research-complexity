import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StationaryRecords

/-- Sum of positive and negative choices at a stop, for an arbitrary signed mass. -/
theorem mass (u v z p : ℝ) :
    ((1-p)*u/2+p*v + (1-p)*v+p*(u+z)/2) +
    ((1-p)*u/2+p*(u-z)/2) = u+v := by ring

/-- At stationarity the surviving signed terms cancel and return adds pc/2. -/
theorem returnMass (p c a : ℝ) :
    (a*(p*c/2)/2+p*c/2) - a*(p*c/2)/2 = p*c/2 := by ring

/-- Summing over one missing fair coordinate erases the entire run bias. -/
theorem fragment (b x : ℝ) :
    ((1+b*x)+(1-b*x))/2 = 1 := by ring

/-- Eliminate the two aggregate coordinates of the difference map B
    against (a²-p²) times the image of C. -/
theorem projection (a p s v z c : ℝ) :
    (a^2-p^2)*(z+p*c*v) - p*c*(a*(a*v+p*s)-p*(p*v)) =
    (a^2-p^2)*z - a*p^2*c*s := by ring

/-- Multiplicative monotonicity for the clean full-window statistic. -/
theorem extend (x y u v : ℝ) (hx : 0 ≤ y) (h : y ≤ x)
    (hu : 0 ≤ u) (k : v ≤ u) : y*v ≤ x*u := by
  exact (mul_le_mul_of_nonneg_left k hx).trans (mul_le_mul_of_nonneg_right h hu)

/-- Every possible start has stationary mass p/2.
    w absorbs the geometric tail and its per-run information. -/
theorem starts (n p w : ℝ) (h : n*p = 1) :
    n*(p/2*p*w) = p*w/2 := by
  rw [show n*(p/2*p*w) = n*p*(p*w/2) by ring, h, one_mul]

#print axioms mass
#print axioms returnMass
#print axioms fragment
#print axioms projection
#print axioms extend
#print axioms starts
end StationaryRecords
