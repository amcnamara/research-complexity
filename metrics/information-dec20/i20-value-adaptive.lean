import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueAdaptive

/-- The three disjoint classification events force the adaptive
radius, independently of the rule used to sample the centre. -/
theorem adaptive (q0 q1 q2 e : ℝ) (mass : q0+q1+q2 = 1)
    (h0 : 1-q0 ≤ e) (h1 : 8/9-q1 ≤ e) (h2 : 2/3-q2 ≤ e) :
    14/27 ≤ e := by
  linarith

/-- Splitting the middle event gives the fixed-continuation lower bound. -/
theorem fixed (u v w z e : ℝ) (mass : u+v+w+z = 1)
    (a : 1-u ≤ e) (b : 2/3-v ≤ e) (c : 2/3-w ≤ e) (d : 2/3-z ≤ e) :
    1/2 ≤ e := by
  linarith

/-- Uniformly chosen triple class, with error at most one half in TV. -/
theorem gain (p0 p1 p2 : ℝ)
    (a : 1-p0 ≤ 1/2) (b : 8/9-p1 ≤ 1/2) (c : 2/3-p2 ≤ 1/2) :
    (p0+p1+p2)/3 ≥ 1/3 + 1/54 := by
  linarith

#print axioms adaptive
#print axioms fixed
#print axioms gain
end ValueAdaptive
