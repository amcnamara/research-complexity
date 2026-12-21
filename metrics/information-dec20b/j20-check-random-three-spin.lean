import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CornerCheck

/-- Replace a monomial by its value at one corner times the primed
sign ratios. Mixed triples require two independent agreements. -/
theorem mixedSquare (s t : ℝ) (hs : s*s = 1) (ht : t*t = 1) :
    ((1+s)*(1+t))^2 = 4*(1+s)*(1+t) := by
  rw [mul_pow, show (1+s)^2 = 2*(1+s) by nlinarith,
    show (1+t)^2 = 2*(1+t) by nlinarith]
  ring

theorem pureSquare (s : ℝ) (hs : s*s = 1) :
    (2*(1+s))^2 = 8*(1+s) := by nlinarith

/-- Distinct triples split into disjoint groups of size floor(n/3).
The remainder s has size at most two. -/
theorem blockCount (n r s : ℝ) (hn : 6 ≤ n) (hs : s ≤ 2) (ht : n = 3*r+s) :
    (n-1)*(n-2) ≤ 3*n*r := by
  nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ n by linarith)]

theorem mgfCost (v r : ℝ) (hr : 0 < r) (hv : 0 ≤ v) (h : 512*v ≤ r) :
    5*v/4 + 8*v^2/r ≤ 81*v/64 := by
  have h' : 8*v^2/r ≤ v/64 := by
    apply (div_le_iff₀ hr).mpr
    nlinarith [mul_le_mul_of_nonneg_right h hv]
  linarith

#print axioms mixedSquare
#print axioms pureSquare
#print axioms blockCount
#print axioms mgfCost
end CornerCheck
