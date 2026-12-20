import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BandReview
/-- Conditional variance exceeds 64 and the probe adds variance four.
Use a Gaussian reference of that same variance to bound information. -/
theorem probe (v info gain : ℝ) (large : 64 < v)
    (upper : info ≤ v / 8) (lower : v - 4 ≤ gain) :
    60 + 4*info ≤ 2*gain ∧ 4*info ≤ gain := by
  constructor <;> linarith

/-- Expected information and active steps including the terminal failure case. -/
theorem duration (d info steps gain : ℝ)
    (hi : 4*info ≤ gain) (ht : 60*steps ≤ gain)
    (budget : gain ≤ 2*(d+info)) :
    info ≤ d ∧ 15*steps ≤ d := by
  constructor <;> linarith

/-- Compare the event without imposing a bound on the shift field. -/
theorem widen (score approx shift radius tol : ℝ)
    (hit : |score + shift| ≤ radius) (near : |score - approx| ≤ tol) :
    |approx + shift| ≤ radius + tol := by
  calc
    _ = |(score + shift) - (score - approx)| := by congr 1; ring
    _ ≤ _ := (abs_sub _ _).trans (add_le_add hit near)

#print axioms probe
#print axioms duration
#print axioms widen
end BandReview
