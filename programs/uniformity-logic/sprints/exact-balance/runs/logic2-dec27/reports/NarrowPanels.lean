import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NarrowPanels

-- t = Dp, c is the second factorial moment.
theorem collision (t c : ℚ) (ht : t ≤ 1/4)
    (pos : 0 ≤ t) (upper : c ≤ t^2 + t/4) : c ≤ t/2 := by
  nlinarith

theorem address (u v j : ℚ) (gain : v ≤ u/2+8) (slots : j ≤ u) :
    j ≤ 2*(u-v)+16 := by linarith

-- Conditional slope a for X given Y and c for Y given X.
theorem initial (p a c : ℚ) (hp : p ≤ 1/2)
    (up : a ≤ 1-p) (low : -p ≤ a) (hc : -1 ≤ c) (uc : c ≤ 1) :
    a*c ≤ 1-p := by
  rcases le_total 0 a with h|h
  · nlinarith
  · nlinarith

-- AND for a density at least half. OR follows by complementation.
theorem central (x : ℚ) (lo : 1/2 ≤ x) (hi : x ≤ 3/4) :
    1/4 ≤ x^2 ∧ x^2 ≤ 3/4 ∧
    (x*(1-x))^2 * 7 ≥ x^2*(1-x^2) := by
  refine ⟨by nlinarith, by nlinarith, ?_⟩
  have a : 0 ≤ (1-x)*(6-8*x) := mul_nonneg (by linarith) (by linarith)
  linarith [mul_nonneg (sq_nonneg x) a]

-- The first output's joint coefficient has squared magnitude h.
theorem improve (r u h : ℚ) (pos : 0 ≤ r) (hr : r ≤ 1) (large : 1/7 ≤ h)
    (cs : u ≤ r*(1-h)+r^2*h) : u ≤ r*(1-(1-r)/7) := by
  have a : 0 ≤ r*(1-r)*(h-1/7) :=
    mul_nonneg (mul_nonneg pos (by linarith)) (by linarith)
  linarith

theorem regimes (r u : ℚ) (pos : 0 ≤ r) (upper : r ≤ 1)
    (step : u ≤ r*(1-(1-r)/7)) :
    u ≤ r ∧ (1/2 ≤ r → (15/14)*(1-r) ≤ 1-u) ∧
    (r ≤ 1/2 → u ≤ (13/14)*r) := by
  refine ⟨by nlinarith, ?_, ?_⟩
  · intro l
    nlinarith [mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr upper)]
  · intro h
    nlinarith

-- Disagreement when the first output is close to balanced.
theorem disagreement (x y z d : ℚ) (lo : 1/2-d ≤ x) (hi : x ≤ 1/2+d)
    (hy : 0 ≤ y) (uy : y ≤ 1) (cov : z - x*y ≤ d/4) :
    1/2 - 3*d/2 ≤ x+y-2*z := by
  linarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr uy),
    mul_nonneg (sub_nonneg.mpr hi) hy]

theorem minimax (d a b : ℚ) (pos : 0 < d)
    (first : a ≤ 1/4 - 4*d + d) (other : b ≤ a) : a+b < 1/2 - 3*d := by
  linarith

theorem votes (M bad q n x errors : ℚ) (pm : 0 < M) (pq : 0 < q)
    (pn : 0 < n) (px : 0 ≤ x) (hbad : bad ≤ M/16)
    (count : x*(M/2-bad) ≤ errors) (cap : errors*q ≤ M*n) :
    x*q < 3*n := by
  have l : x*(7*M/16) ≤ errors := by nlinarith
  have v := (mul_le_mul_of_nonneg_right l pq.le).trans cap
  apply lt_of_mul_lt_mul_left _ pm.le
  linarith [mul_pos pm pn]

#print axioms collision
#print axioms address
#print axioms initial
#print axioms central
#print axioms improve
#print axioms regimes
#print axioms disagreement
#print axioms minimax
#print axioms votes
end NarrowPanels
