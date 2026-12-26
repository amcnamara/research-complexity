import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ConditionalCost

/-- Shannon submodularity on 123 and 234, with two covers of the
    five groups. r_i is entropy conditional on the neighbors of i.
    The h_i may be upper bounds on the individual entropies. -/
theorem pentagon (joint h0 h1 h2 h3 h4 r0 r1 r2 r3 r4 pair tripL tripR four : ℝ)
    (first : joint ≤ h0 + pair + r1 + r4)
    (second : joint ≤ four + r0)
    (submod : four + pair ≤ tripL + tripR)
    (left : tripL ≤ h1 + h3 + r2)
    (right : tripR ≤ h2 + h4 + r3) :
    (h0-r0)+(h1-r1)+(h2-r2)+(h3-r3)+(h4-r4) ≤
        2*((h0+h1+h2+h3+h4)-joint) := by
  linarith only [first, second, submod, left, right]

/-- Applying the half-deficit inequality after conditioning on the
    neighbors. The rest of the pins can only lower residual entropy. -/
theorem one (pin rem pref cap v : ℝ)
    (localBound : pin + rem + v - cap ≤ -(cap-pin)/2)
    (leH : pref ≤ rem) :
    pref + v ≤ (cap-pin)/2 := by
  linarith only [localBound, leH]

/-- Sum of the full marginal increments, from one law. -/
theorem charge (full pins ordinary special weighted cap : ℝ)
    (chain : full ≤ pins - cap + ordinary + special)
    (covered : ordinary ≤ 0)
    (localBound : special ≤ weighted/2)
    (graph : weighted ≤ 2*(cap-pins)) :
    full ≤ 0 := by
  linarith only [chain, covered, localBound, graph]

/-- Convex lower tangent for the dual square root curvature,
    after multiplication by the positive cube of its value. -/
theorem curvature (k : ℝ) (hk : 0 < k) :
    4 - 2*k ≤ k + 1/k^3 := by
  have h : 0 ≤ (k-1)^2*(3*k^2+2*k+1) := by
    exact mul_nonneg (sq_nonneg _) (by linarith only [sq_nonneg k, hk])
  rw [add_comm k (1/k^3), ← sub_le_iff_le_add, le_div_iff₀ (pow_pos hk 3)]
  linarith only [h]

#print axioms pentagon
#print axioms one
#print axioms charge
#print axioms curvature
end ConditionalCost
