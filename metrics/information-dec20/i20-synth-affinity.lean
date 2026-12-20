import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PathAffinity

/-- For 0 < p ≤ q, u = sqrt(p/q). The three areas are p,
q*u and p/u-p. Their average over the two orientations is q*u. -/
theorem areas (p q u : ℝ) (hp : p = u^2*q) (hu : 0 < u) :
    (p+q*u+(p/u-p))/2 = q*u := by
  have h : p/u = q*u := by
    rw [div_eq_iff hu.ne', hp]
    ring
  rw [h]
  ring

/-- Total propagated error budget. K is a coefficient bound, A is
a uniform upper bound on the anchor norm conversion factor. -/
theorem propagation (K A q θ mass B C C' D E E' : ℝ)
    (hK : 1 ≤ K) (ha : 0 ≤ A) (hq : 1 ≤ q) (ht : 0 ≤ θ)
    (hm : mass ≤ 2) (hb : B ≤ K*mass) (hc : C ≤ 3*K)
    (hd : D ≤ θ*(B+q*C)) (hs : C' ≤ B+D)
    (small : 5*θ*q ≤ 1) (law : E' ≤ E+A*D) :
    C' ≤ 3*K ∧ E' ≤ E+A*(5*θ*q*K) := by
  have hk : 0 ≤ K := by linarith
  have hq0 : 0 ≤ q := by linarith
  have hb' : B ≤ 2*K := by linarith [mul_le_mul_of_nonneg_left hm hk]
  have hsum : B+q*C ≤ 5*q*K := by
    linarith [mul_le_mul_of_nonneg_left hc hq0, mul_le_mul_of_nonneg_right hq hk]
  have hd' : D ≤ 5*θ*q*K := by linarith [mul_le_mul_of_nonneg_left hsum ht]
  constructor
  · linarith [mul_le_mul_of_nonneg_right small hk]
  · linarith [mul_le_mul_of_nonneg_left hd' ha]

#print axioms areas
#print axioms propagation
end PathAffinity
