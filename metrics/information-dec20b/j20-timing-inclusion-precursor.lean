import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrecursorCharge

/-- A binary selector loses the indicated amount of displacement. -/
theorem displacement (x z y : ℝ) (h : (1-z)*y = z+(1-2*z)*x) :
    (1-z)*(2*x-y) = x-z := by
  linarith

/-- Bound the ratio of a single input divergence to selector loss,
    on the side where logarithmic growth is needed. -/
theorem rare (x z : ℝ) (hz : 0 ≤ z) (hx : 2*z ≤ x) :
    x*(x+z) ≤ 6*(x-z)^2 := by
  have : 0 ≤ x := by linarith
  nlinarith only [mul_nonneg (sub_nonneg.mpr hx) (show 0 ≤ 5*x-3*z by linarith)]

/-- Telescope in the hybrid order, both with and without the reply. -/
theorem telescope (D E A B G k L : ℝ)
    (h : A-B = D-E) (hb : B ≤ (1-k)*G) (he : 0 ≤ E)
    (heq : A = G+L) : k*G + L ≤ D := by
  linarith

/-- The information charge for the added observations cancels
    against the sum of their local information terms. -/
theorem cancel (T D S N G A c : ℝ) (h : T = D+S-N)
    (hs : S ≤ G+A) (hn : A+c ≤ N) :
    T ≤ D+G-c := by
  linarith

/-- Residual information after selection is charged once. -/
theorem residual (f b a R T : ℝ) (hb : 0 < f)
    (h : f*T ≤ f*b-f*(1-a)*R) :
    T ≤ b-(1-a)*R := by
  apply le_of_mul_le_mul_left _ hb
  linarith

#print axioms displacement
#print axioms rare
#print axioms telescope
#print axioms cancel
#print axioms residual
end PrecursorCharge
