import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace SecantShift

/-- A nonstar tree of order i ≥ 4 has independence number at most i-2.
Bound the error of the trial prediction (i+2)/3 on its entire range. -/
theorem nonstar (i a : ℝ) (hi : 4 ≤ i) (lower : i/2 ≤ a) (upper : a ≤ i-2) :
    0 ≤ 3*a-i-2 ∧ 3*a-i-2 ≤ 2*i-8 := by
  constructor <;> linarith

/-- Numerators in the variance sum, using i stars and the remaining
Cayley trees. N and fac are the tree count and the factorial. -/
noncomputable def piece (i N fac zpow : ℝ) :=
  2*zpow*((N-i)*(2*i-8)^2+i*(2*i-5)^2)/(9*fac)

theorem cap :
    let z : ℝ := 21/100
    1/9 + piece 3 3 6 z + piece 4 16 24 (z^2) +
      piece 5 125 120 (z^3) + piece 6 1296 720 (z^4) +
      piece 7 16807 5040 (z^5) + piece 8 262144 40320 (z^6) +
      (5/2)*(8/9)*9^9*z^7/362880 < 47/200 := by
  norm_num [piece]

/-- A point supporting the curve with too small a projection defeats
the claimed lower secant bound via every sufficiently short right step. -/
theorem rightStep (D p h m t next : ℝ)
    (cost : D^2 = p^2 + 2*h) (cover : next^2 ≤ (p+t)^2 + 2*h)
    (ht : 0 < t) (short : t < 2*(D*m-p)) (pos : 0 ≤ D+m*t) :
    next < D + m*t := by
  by_contra! hn
  have cmp := mul_self_le_mul_self pos hn
  linarith only [cost, cover, cmp, mul_lt_mul_of_pos_right short ht,
    sq_nonneg (m*t)]

/-- At slope threshold 1/√2, the test at a supporting count compares
the fixed-count and count-only parts of its cost. -/
theorem compare (D p h m : ℝ) (cost : D^2 = p^2 + 2*h)
    (hd : 0 < D) (hp : 0 ≤ p) (hm : 0 < m) (half : m^2 = 1/2) :
    p < D*m ↔ p^2/2 < h := by
  have eq : (D*m)^2 = (p^2+2*h)/2 := by rw [mul_pow, cost, half]; ring
  have pos := mul_pos hd hm
  constructor
  · intro lt
    linarith [mul_pos (sub_pos.mpr lt) (add_pos_of_pos_of_nonneg pos hp)]
  · intro gap
    by_contra! hn
    linarith [mul_self_le_mul_self pos.le hn]

/-- Cost outside the required revealed displacement. -/
theorem reserve (u v : ℝ) (hu : 0 ≤ u) (hv : 29*u/100 ≤ v) :
    52*u^2/100 ≤ (u-v)^2/2 + 2*(4*v/3-u/50)^2 := by
  linarith only [sq_nonneg (v-29*u/100), sq_nonneg u,
    mul_nonneg hu (sub_nonneg.mpr hv)]

#print axioms nonstar
#print axioms cap
#print axioms rightStep
#print axioms compare
#print axioms reserve
end SecantShift
