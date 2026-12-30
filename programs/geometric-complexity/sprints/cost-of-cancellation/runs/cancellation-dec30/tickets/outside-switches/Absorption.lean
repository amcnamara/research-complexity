import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OutsideAbsorption

/-- Plus and minus losses over separated intervals pay for their gap.
Inputs are lower bounds after comparing to the other old face. -/
theorem separated (a b hi lo t pa ma pb mb : ℝ)
    (plus : pb - pa ≤ a) (minus : ma - mb ≤ b)
    (left : pa - ma ≤ 2 * t * hi) (right : 2 * t * lo ≤ pb - mb) :
    2 * t * (lo-hi) ≤ a+b := by linarith

/-- Values of the code on the two target components can be exchanged
without changing the total code. The negative components are held fixed. -/
theorem exchange (x y v w : ℝ) :
    (x+v)+(y+w) = (y+v)+(x+w) := by ring

/-- Whichever of the swaps moves the radius upward, the best triple
gets at least one complete unit of gain times the chosen scale. -/
theorem gain (M base best x lo hi : ℝ) (hm : 0 ≤ M)
    (away : hi+1 ≤ x ∨ x+1 ≤ lo)
    (plus : base+M*(x-hi) ≤ best) (minus : base+M*(lo-x) ≤ best) :
    base + M ≤ best := by
  rcases away with h|h
  · nlinarith [mul_nonneg hm (show 0 ≤ x-hi-1 by linarith)]
  · nlinarith [mul_nonneg hm (show 0 ≤ lo-x-1 by linarith)]

/-- One fixed radius supports every coordinate regardless of which
representation exhibited the exchange. Gives (5) with E = 0 and (7). -/
theorem fit (u r base best M e E : ℝ)
    (hu : |u| ≤ base) (hr : |r| ≤ e) (budget : e+E ≤ M)
    (enlarge : base+M ≤ best) : |u+r| ≤ best-E :=
  (abs_add_le _ _).trans (by linarith)

/-- The additional scalar is nonnegative by extending an outside winner. -/
theorem scalar (r y a e : ℝ) (extend : y+a ≤ r) (bound : -e ≤ a) :
    0 ≤ r-y+e := by linarith

/-- Expand the three outside slacks, reduced box and scalar in Section 6.
l and m are the two *unshifted* outside price readings on t+ and t-.
p and q are their codes. z is the remaining price sum norm. -/
theorem allRows (r y a b w l m p q M C z u e : ℝ) :
    (y-w) + (a-(l+M*z*p)) + (b-(m-M*z*q)) +
      ((M*(2*C+p-q)-e)*z-u) + (r-y+e*z) =
    r+a+b+2*C*M*z-(w+l+m)-u := by ring

/-- The only changing box slots have exact absolute payment. -/
theorem payment (z x : ℝ) :
    max z 0 * |-x| + max (-z) 0 * |x| = |z| * |x| := by
  rw [abs_neg]
  rcases le_total 0 z with hz|hz
  · rw [abs_of_nonneg hz, max_eq_left hz, max_eq_right (neg_nonpos.mpr hz)]
    ring
  · rw [abs_of_nonpos hz, max_eq_right hz, max_eq_left (neg_nonneg.mpr hz)]
    ring

#print axioms separated
#print axioms exchange
#print axioms gain
#print axioms fit
#print axioms scalar
#print axioms allRows
#print axioms payment
end OutsideAbsorption
