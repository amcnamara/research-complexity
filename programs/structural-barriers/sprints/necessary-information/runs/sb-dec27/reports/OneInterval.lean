import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Conditional inequalities for the single-interval bound.
The list extraction, counting and projection arguments are in one_interval.md. -/
namespace OneInterval

-- At a point count good horizontal directions, vertical membership,
-- fields present and the indicator for a same-field triple.
theorem point (r k v m e : ℝ) (hr : 2 ≤ r) (hk : k ≤ r)
    (hv : v = 0 ∨ v = 1) (he : 0 ≤ e) (hm : v ≤ m)
    (cover : 1 < k → 1 ≤ m)
    (collision : 1 < k → v = 1 → m < 2 → 1 ≤ e) :
    k + (r-1)*v ≤ 1+(r-1)*(m+e) := by
  have hr' : 0 ≤ r-1 := by linarith
  by_cases small : k ≤ 1
  · nlinarith only [small, mul_nonneg hr' (show 0 ≤ m+e-v by linarith)]
  have sep : 1+v ≤ m+e := by
    rcases hv with h | h
    · linarith [cover (lt_of_not_ge small)]
    by_cases big : 2 ≤ m
    · linarith
    linarith [collision (lt_of_not_ge small) h (lt_of_not_ge big)]
  nlinarith only [hk, mul_nonneg hr' (show 0 ≤ m+e-1-v by linarith)]

-- A squared projection estimate forces the same-field loss to be small.
theorem projection (m a e : ℝ) (hm : 0 ≤ m) (ha : 0 ≤ a)
    (hsize : m ≤ a^2) (hproj : e^2 ≤ m^3) : e ≤ a*m := by
  by_contra! h
  have h1 : (a*m)^2 < e^2 := by
    nlinarith only [mul_pos (sub_pos.mpr h)
      (show 0 < e+a*m by linarith [mul_nonneg ha hm])]
  nlinarith only [h1, hproj, mul_le_mul_of_nonneg_right hsize (sq_nonneg m)]

theorem limitCost (r c H V : ℝ) (hr : 2 ≤ r)
    (hh : 2/3 ≤ H) (hv : 2/3 ≤ V)
    (incidence : r*H+(r-1)*V ≤ 1+(r-1)*c) :
    4*r-5 ≤ 3*(r-1)*c := by
  nlinarith only [incidence, mul_nonneg (show 0 ≤ r by linarith)
    (show 0 ≤ H-2/3 by linarith), mul_nonneg (show 0 ≤ r-1 by linarith)
    (show 0 ≤ V-2/3 by linarith)]

-- t is the extra plane fraction and x the probability of all layers.
theorem lottery (r t x : ℝ)
    (ht : 3*(r-1)*t = r-2) (hx : 3*x*(1-t) = 1) :
    (1-x)+x*t = 2/3 ∧
    r*x+(1-x)*(1+(r-1)*t) = 2*r/3 ∧
    3*(r-1)*(1+t) = 4*r-5 := by
  constructor
  · linarith
  constructor
  · linarith only [ht, congrArg (fun y : ℝ => (r-1)*y) hx]
  · linarith

theorem fourDirections : 3*(3-1)*(7/6 : ℝ) = 4*3-5 := by norm_num

#print axioms point
#print axioms projection
#print axioms limitCost
#print axioms lottery
#print axioms fourDirections
end OneInterval
