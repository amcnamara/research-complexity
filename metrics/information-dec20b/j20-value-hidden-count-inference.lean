import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BlockObservation

/-- At a fixed number of full blocks outside the two tested ones,
the midpoint-weighted contrast adds the two adjacent densities. -/
theorem midpoint (a b c h k : ℝ) :
    a*((h+c*(k+1-1/2))-(h+c*k)) -
    b*((h+c*(k-1/2))-(h+c*k)) = (a+b)*c/2 := by ring

/-- Within d, every nonzero signed gap is repeated on all within pairs.
A deterministic midpoint split therefore recovers either orientation. -/
theorem split (a b lo hi x t : ℝ)
    (ht : 0 ≤ t) (lb : a-t ≤ lo)
    (ua : hi ≤ b+t)
    (wide : 6*t < hi-lo) :
    (x ≤ a+t → x < (lo+hi)/2) ∧ (b-t ≤ x → (lo+hi)/2 < x) := by
  constructor <;> intro h <;> linarith

/-- An evidence event of mass p can amplify TV loss by at most 1/p.
Here z bounds the sum of the absolute errors inside the event. -/
theorem evidence (p q z t d : ℝ)
    (hz : z + |p-q| ≤ 2*t) (hd : 2*p*d ≤ z + |p-q|) :
    p*d ≤ t := by linarith

#print axioms midpoint
#print axioms split
#print axioms evidence
end BlockObservation
